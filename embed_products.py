"""
embed_products.py
=================
One-time script to build the ChromaDB vector index from products.py.

Run this:
  - Once on first setup
  - Any time you add, edit, or remove a product in products.py

Usage:
    python embed_products.py

What it does:
    1. Reads all products from products.py
    2. Builds rich text chunks from each product's data
    3. Generates embeddings using a local sentence-transformers model
    4. Saves everything to ./chroma_db/ (persists across runs)

Dependencies:
    pip install chromadb sentence-transformers
    
"""

import os
import chromadb
from chromadb.utils import embedding_functions
from products import PRODUCTS, get_product_full_context

# ─────────────────────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────────────────────

CHROMA_DB_PATH = "./chroma_db"
COLLECTION_NAME = "qbs_products"

# Free local embedding model — no API key needed, runs on CPU
# ~90MB download on first run, cached after that
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


# ─────────────────────────────────────────────────────────────────────────────
# BUILD RICH TEXT CHUNKS FROM EACH PRODUCT
# ─────────────────────────────────────────────────────────────────────────────

def build_product_document(key: str, product: dict) -> str:
    """
    Build a single rich text string for a product.
    This is what gets embedded — the richer it is, the better the retrieval.
    We include multiple phrasings so semantic search finds it from varied queries.
    """
    features = ' | '.join(product['key_features'])
    usps = ' | '.join(product['usps'])
    use_cases = ' | '.join(product['use_cases'])
    keywords = ', '.join(product['keywords'])

    doc = f"""
Product Name: {product['name']}
Tagline: {product['tagline']}
Category: {product['category']}
Target Audience: {product['target_audience']}

What it does: {product['tagline']}
Problem it solves: {product['problem_solved']}

Key Features: {features}

Unique Selling Points: {usps}

Use Cases: {use_cases}

Keywords and topics: {keywords}

Full description:
{get_product_full_context(key)}
""".strip()

    return doc


# ─────────────────────────────────────────────────────────────────────────────
# MAIN — BUILD OR REBUILD THE INDEX
# ─────────────────────────────────────────────────────────────────────────────

def build_index():
    print("🚀 Building ChromaDB product index...")
    print(f"   Model: {EMBEDDING_MODEL}")
    print(f"   DB Path: {CHROMA_DB_PATH}")
    print(f"   Products to index: {len(PRODUCTS)}\n")

    # Init ChromaDB with persistent local storage
    client = chromadb.PersistentClient(path=CHROMA_DB_PATH)

    # Use local sentence-transformers model (free, no API key)
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL
    )

    # Delete and recreate collection to ensure clean rebuild
    try:
        client.delete_collection(name=COLLECTION_NAME)
        print("   🗑️  Deleted existing collection for clean rebuild")
    except Exception:
        pass  # Collection didn't exist yet, that's fine

    collection = client.create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"}  # Cosine similarity for semantic search
    )

    # Build and add documents
    documents = []
    ids = []
    metadatas = []

    for key, product in PRODUCTS.items():
        doc = build_product_document(key, product)
        documents.append(doc)
        ids.append(key)
        metadatas.append({
            'product_key': key,
            'name': product['name'],
            'category': product['category'],
            'calendar_type': product['calendar_type'],
            'emoji': product['emoji'],
            'tagline': product['tagline'],
        })
        print(f"   📝 Prepared: {product['emoji']} {product['name']}")

    # Add all documents (batch for efficiency)
    collection.add(
        documents=documents,
        ids=ids,
        metadatas=metadatas
    )

    print(f"\n✅ Index built successfully!")
    print(f"   {len(PRODUCTS)} products indexed in '{COLLECTION_NAME}'")
    print(f"   Stored at: {os.path.abspath(CHROMA_DB_PATH)}")
    print(f"\n💡 Re-run this script any time you update products.py")


if __name__ == "__main__":
    build_index()