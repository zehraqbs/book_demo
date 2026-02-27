"""
product_matcher.py
==================
ChromaDB-powered semantic product retrieval.
Handles both product recommendation and product Q&A context injection.

Usage in chatbot_brain.py:
    matcher = ProductMatcher()
    matches = matcher.match_products("we need help with warehouse inventory")
    context = matcher.get_qa_context("does xource integrate with SAP?")
"""

import chromadb
from chromadb.utils import embedding_functions
from products import PRODUCTS, get_product_full_context, get_product_summary

# ─────────────────────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────────────────────

CHROMA_DB_PATH = "./chroma_db"
COLLECTION_NAME = "qbs_products"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


class ProductMatcher:
    """
    Semantic product retrieval using ChromaDB and local embeddings.
    
    Two main methods:
      - match_products(text)   → returns top N product matches for recommendation
      - get_qa_context(text)   → returns product context string for Groq prompt injection
    """

    def __init__(self):
        """Initialize ChromaDB client and load collection."""
        self._client = None
        self._collection = None
        self._ef = None
        self._initialized = False
        self._init()

    def _init(self):
        """Lazy initialization — load ChromaDB and embedding model."""
        try:
            self._ef = embedding_functions.SentenceTransformerEmbeddingFunction(
                model_name=EMBEDDING_MODEL
            )
            self._client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
            self._collection = self._client.get_collection(
                name=COLLECTION_NAME,
                embedding_function=self._ef
            )
            self._initialized = True
            print(f"✅ ProductMatcher initialized ({self._collection.count()} products loaded)")
        except Exception as e:
            print(f"⚠️  ProductMatcher init failed: {e}")
            print("   → Run: python embed_products.py")
            self._initialized = False

    # ─────────────────────────────────────────────────────────────────────────
    # PUBLIC: PRODUCT RECOMMENDATION
    # ─────────────────────────────────────────────────────────────────────────

    def match_products(self, user_text: str, top_n: int = 3) -> list[dict]:
        """
        Find the most relevant products for a user's requirement.
        
        Args:
            user_text: The user's plain-text requirement or problem description
            top_n: Number of top matches to return (default 3)
            
        Returns:
            List of dicts, each containing:
              - key: product key from products.py
              - name: product display name
              - emoji: product emoji
              - tagline: one-line description
              - category: product category
              - score: similarity score (0-1, higher is better)
              - problem_solved: what problem this product solves
              - top_features: top 3 features
              - usps: unique selling points
        """
        if not self._initialized or not user_text.strip():
            return self._fallback_matches(top_n)

        try:
            results = self._collection.query(
                query_texts=[user_text],
                n_results=min(top_n, self._collection.count()),
                include=['metadatas', 'distances']
            )

            matches = []
            metadatas = results.get('metadatas', [[]])[0]
            distances = results.get('distances', [[]])[0]

            for metadata, distance in zip(metadatas, distances):
                key = metadata.get('product_key')
                product = PRODUCTS.get(key, {})

                if not product:
                    continue

                # ChromaDB cosine distance → similarity score (0 to 1)
                score = round(1 - distance, 3)

                matches.append({
                    'key': key,
                    'name': product['name'],
                    'emoji': product['emoji'],
                    'tagline': product['tagline'],
                    'category': product['category'],
                    'score': score,
                    'problem_solved': product['problem_solved'],
                    'top_features': product['key_features'][:3],
                    'usps': product['usps'][:2],
                    'calendar_type': product['calendar_type'],
                })

            return matches

        except Exception as e:
            print(f"❌ ProductMatcher.match_products error: {e}")
            return self._fallback_matches(top_n)

    # ─────────────────────────────────────────────────────────────────────────
    # PUBLIC: PRODUCT Q&A CONTEXT INJECTION
    # ─────────────────────────────────────────────────────────────────────────

    def get_qa_context(self, user_question: str, top_n: int = 2) -> str:
        """
        Retrieve relevant product context for answering a product question.
        Returns a formatted string ready to inject into a Groq system prompt.
        
        Args:
            user_question: The user's question about a product
            top_n: How many products to pull context from (usually 1-2)
            
        Returns:
            Formatted string with full product context, or empty string if unavailable
        """
        if not self._initialized or not user_question.strip():
            return ""

        try:
            results = self._collection.query(
                query_texts=[user_question],
                n_results=min(top_n, self._collection.count()),
                include=['metadatas', 'distances']
            )

            metadatas = results.get('metadatas', [[]])[0]
            distances = results.get('distances', [[]])[0]

            # Only include products above relevance threshold (distance < 0.6)
            relevant_contexts = []
            for metadata, distance in zip(metadatas, distances):
                if distance > 0.6:
                    continue  # Not relevant enough
                key = metadata.get('product_key')
                context = get_product_full_context(key)
                if context:
                    relevant_contexts.append(context)

            if not relevant_contexts:
                return ""

            return "\n\n---\n\n".join(relevant_contexts)

        except Exception as e:
            print(f"❌ ProductMatcher.get_qa_context error: {e}")
            return ""

    # ─────────────────────────────────────────────────────────────────────────
    # PUBLIC: CHECK IF A MESSAGE IS A PRODUCT QUESTION
    # ─────────────────────────────────────────────────────────────────────────

    def is_product_question(self, user_text: str) -> bool:
        """
        Heuristic check: is this message likely a question about a product?
        Used to decide whether to inject product context into the Groq prompt.
        
        Returns True for questions like:
          - "does it support SAP?"
          - "what features does Xource have?"
          - "how does Lockkeyz handle SSO?"
          - "which product is best for inventory?"
        """
        question_signals = [
            '?', 'does', 'do you', 'can it', 'how does', 'what is', 'what are',
            'tell me about', 'explain', 'feature', 'support', 'integrate',
            'which product', 'best for', 'suitable for', 'help with',
            'difference between', 'compare', 'vs', 'versus',
        ]
        text_lower = user_text.lower()
        return any(signal in text_lower for signal in question_signals)

    # ─────────────────────────────────────────────────────────────────────────
    # INTERNAL: FALLBACK IF CHROMADB NOT AVAILABLE
    # ─────────────────────────────────────────────────────────────────────────

    def _fallback_matches(self, top_n: int) -> list[dict]:
        """
        Return first N products as a fallback when ChromaDB is unavailable.
        Not ideal for recommendation quality but keeps the bot functional.
        """
        print("⚠️  Using fallback product matching (ChromaDB unavailable)")
        results = []
        for key, product in list(PRODUCTS.items())[:top_n]:
            results.append({
                'key': key,
                'name': product['name'],
                'emoji': product['emoji'],
                'tagline': product['tagline'],
                'category': product['category'],
                'score': 0.0,
                'problem_solved': product['problem_solved'],
                'top_features': product['key_features'][:3],
                'usps': product['usps'][:2],
                'calendar_type': product['calendar_type'],
            })
        return results

    # ─────────────────────────────────────────────────────────────────────────
    # UTILITY: FORMAT MATCHES FOR DISPLAY
    # ─────────────────────────────────────────────────────────────────────────

    def format_matches_for_chat(self, matches: list[dict]) -> str:
        """
        Format match results as a readable chat message.
        Used when the bot presents product recommendations to the user.
        """
        if not matches:
            return "I couldn't find a strong match. Let me show you all our products."

        lines = ["Based on what you've described, here are the best matches:\n"]

        for i, match in enumerate(matches, 1):
            lines.append(
                f"{i}. {match['emoji']} **{match['name']}** — {match['tagline']}\n"
                f"   _{match['problem_solved']}_\n"
            )

        lines.append("Which of these sounds most relevant? You can also ask me anything about them.")
        return "\n".join(lines)