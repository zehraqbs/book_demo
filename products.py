"""
products.py
===========
Single source of truth for all QBS product information.
To add a product: add a new entry to PRODUCTS dict.
To remove a product: delete the entry. Nothing else breaks.
To edit a product: update the fields here. Re-run embed_products.py after any change.
"""

PRODUCTS = {

    # ─────────────────────────────────────────────
    # HR & RECRUITMENT
    # ─────────────────────────────────────────────

    'xource_ai': {
        'name': 'Xource.ai',
        'tagline': 'AI-Powered Recruitment Platform',
        'category': 'HR & Recruitment',
        'emoji': '🎯',
        'calendar_type': 'zehra',
        'target_audience': 'HR teams, recruiters, hiring managers, recruitment agencies, clients',
        'problem_solved': (
            'Manual candidate screening is slow and inaccurate. Valuable talent is lost '
            'due to poor visibility. Job descriptions and evaluations lack consistency. '
            'Collaboration between clients and recruiters is fragmented and inefficient.'
        ),
        'key_features': [
            'AI-driven candidate sourcing and shortlisting',
            'Resume parsing and profile enrichment using NLP',
            'Smart matching engine aligning candidates with job requirements',
            'AI Resume Summary and auto-generated candidate overviews',
            'AI-powered Job Description Generator',
            'AI Interview Question Generator',
            'Integrated dashboard for recruiters and HR teams with customizable KPIs',
            'Bulk resume upload and automated enrichment',
            'Natural language search for intuitive candidate discovery',
            'Secure role-based access for Admin, Recruiter, and Client',
            'Predictive hiring analytics and performance benchmarking',
            'Integration with third-party HRMS and job boards',
            'End-to-end recruitment workflow automation',
            'Voice-based candidate screening and feedback analysis',
        ],
        'usps': [
            'Reduces candidate shortlisting time by up to 70%',
            'Enhances recruiter productivity with automated workflows',
            'Improves hiring quality with AI-based relevance matching',
            'Lowers cost-per-hire through automation and analytics',
        ],
        'use_cases': [
            'Automate screening and shortlisting for high-volume hiring',
            'Standardize job descriptions and interview questions across teams',
            'Give clients real-time visibility into recruitment pipeline',
            'Eliminate manual resume sorting with bulk AI processing',
        ],
        'keywords': [
            'recruit', 'hiring', 'hr', 'resume', 'candidate', 'talent', 'job',
            'screening', 'shortlist', 'interview', 'hrms', 'workforce', 'staffing',
            'applicant', 'cv', 'headhunt', 'onboard',
        ],
    },

    # ─────────────────────────────────────────────
    # FIELD SERVICE MANAGEMENT
    # ─────────────────────────────────────────────

    'fieldsteps': {
        'name': 'Fieldsteps',
        'tagline': 'AI-Assisted Field Service Management Ecosystem',
        'category': 'Field Service Management',
        'emoji': '🔧',
        'calendar_type': 'zehra',
        'target_audience': 'Service operations teams, field technicians, contractors, subcontractors, administrators, planners',
        'problem_solved': (
            'Field operations suffer from inefficient manual job assignment, poor technician '
            'visibility, lack of real-time tracking, and slow resolution times that hurt '
            'customer satisfaction.'
        ),
        'key_features': [
            'Automated technician assignment based on skill, location, and workload',
            'Real-time job progress tracking and technician performance monitoring',
            'Technician onboarding and verified skill profile management',
            'Mobile job management with digital sign-offs and photo uploads',
            'Spare part requests and inventory handling',
            'Ticket creation with separate flows for installation and maintenance',
            'Internal chat and notification system for team coordination',
            'Customer Service Partner Portal (CSPP)',
            'Performance dashboards and SLA visibility',
            'Multi-step photo uploads and signature validation',
            'ERP integration for reporting and billing',
            'Subcontractor and partner access management',
        ],
        'usps': [
            'Smart auto-assignment reduces job allocation errors',
            'Real-time visibility into all active field jobs',
            'Centralized platform for admins, technicians, and partners',
            'Improves first-time fix rates with skill-based job allocation',
        ],
        'use_cases': [
            'Automate technician onboarding and job assignment for service companies',
            'Track field technician performance and SLA compliance in real time',
            'Manage subcontractors and partners from a single platform',
            'Streamline spare part requests and digital job closures',
        ],
        'keywords': [
            'field', 'technician', 'service', 'maintenance', 'job', 'ticket',
            'dispatch', 'contractor', 'subcontractor', 'assignment', 'mobile',
            'on-site', 'installation', 'repair', 'sla', 'workforce', 'field ops',
        ],
    },

    # ─────────────────────────────────────────────
    # CLIENT TICKETING & WORKFLOW
    # ─────────────────────────────────────────────

    'connect_qbs': {
        'name': 'Connect QBS',
        'tagline': 'Unified Client Ticketing & Workflow Portal',
        'category': 'Operations & Workflow',
        'emoji': '🎫',
        'calendar_type': 'zehra',
        'target_audience': 'Businesses, clients, admins, employees seeking structured service request management',
        'problem_solved': (
            'Client requests are unstructured, untracked, and handled inconsistently. '
            'Teams lack visibility into ticket status, deadlines, and accountability, '
            'leading to delays and client dissatisfaction.'
        ),
        'key_features': [
            'Structured ticket lifecycle from creation to closure',
            'SLA timers linked to each ticket priority level',
            'Automated alerts and escalations before SLA breach',
            'Approval, Rework, and Root Cause Analysis (RCA) flows',
            'Role-based transparency for clients, admins, and employees',
            'Real-time performance monitoring dashboards and KPIs',
            'SAP integration for end-to-end process connectivity',
            'Process transformation from manual to automated workflows',
        ],
        'usps': [
            'Up to 60% faster ticket resolution speed',
            '95%+ SLA compliance',
            '30% fewer rework cycles',
            'Full audit trail and accountability at every stage',
        ],
        'use_cases': [
            'Centralize client service requests with full status visibility',
            'Enforce SLA compliance with automated escalations',
            'Reduce rework through structured approval and RCA flows',
            'Replace email-based request handling with a traceable system',
        ],
        'keywords': [
            'ticket', 'client', 'request', 'sla', 'workflow', 'support',
            'helpdesk', 'escalation', 'approval', 'rework', 'service desk',
            'rca', 'root cause', 'portal', 'case management', 'accountability',
        ],
    },

    # ─────────────────────────────────────────────
    # AUTHENTICATION & SECURITY
    # ─────────────────────────────────────────────

    'lockkeyz': {
        'name': 'Lockkeyz',
        'tagline': 'Smart Authentication & Secure Access Management',
        'category': 'Security & Identity',
        'emoji': '🔐',
        'calendar_type': 'zehra',
        'target_audience': 'Organizations needing secure authentication, IT admins, enterprises with third-party access needs',
        'problem_solved': (
            'Credential attacks, account takeovers, and access sprawl expose organizations '
            'to security breaches. Managing identity across multiple systems is complex '
            'and prone to human error.'
        ),
        'key_features': [
            'Time-based One-Time Password (TOTP) for multi-factor authentication',
            'Single Sign-On (SSO) across all connected applications',
            'Phishing-resistant MFA with device binding',
            'Support for OAuth 2.0, SAML 2.0, and OpenID Connect',
            'End-to-end encryption at rest and in transit',
            'Flexible APIs for ERP and third-party identity provider (IdP) integration',
            'Enterprise-grade KYC and document-based identity verification',
            'Address verification and identity-based access control',
            'Cross-platform mobile app (iOS and Android) built on Flutter',
            'Designed for high concurrency with horizontal scalability',
            'Aligns with ISO, SOC, and NIST security standards',
        ],
        'usps': [
            'Unified SSO eliminates password fatigue across apps',
            'Phishing-resistant MFA protects against credential attacks',
            'Modular architecture supports biometrics and AI anomaly detection',
            'Enterprise and consumer-grade in one platform',
        ],
        'use_cases': [
            'Enable MFA for all internal and external-facing applications',
            'Replace password-based login with SSO across the organization',
            'Verify contractor and third-party identities before granting access',
            'Achieve ISO/SOC compliance with audit-ready access logs',
        ],
        'keywords': [
            'authentication', 'login', 'mfa', 'sso', 'security', 'access',
            'password', 'identity', 'kyc', 'otp', 'totp', '2fa', 'two-factor',
            'credentials', 'phishing', 'saml', 'oauth', 'idp', 'biometric',
        ],
    },

    # ─────────────────────────────────────────────
    # VISITOR & BARRIER MANAGEMENT
    # ─────────────────────────────────────────────

    'oakenpass': {
        'name': 'OakenPass',
        'tagline': 'Smart Visitor & Barrier Management System',
        'category': 'Security & Facilities',
        'emoji': '🏢',
        'calendar_type': 'zehra',
        'target_audience': 'Facility managers, security administrators, guards, visitors in offices, hotels, events, gated communities',
        'problem_solved': (
            'Manual visitor entry processes are slow, error-prone, and create security gaps. '
            'Inefficient barrier control, guard miscommunication, and lack of audit trails '
            'lead to unauthorized access and long wait times.'
        ),
        'key_features': [
            'Three-platform ecosystem: Admin Web Portal, Customer Mobile App, Guard Mobile App',
            'Automated visitor registration and QR code generation',
            'Contactless QR-based entry and barrier control',
            'Real-time barrier status dashboard (open, locked, active)',
            'Guard schedule management and shift tracking',
            'Interactive map for barrier and zone assignment',
            'Complete visitor entry history with guard and barrier audit trail',
            'Enable/disable QR validation per barrier or facility-wide',
            'Automated reports and analytics on visitor counts and guard performance',
            'Instant admin-to-guard alerts and instructions',
        ],
        'usps': [
            'Zero manual record-keeping with full digital audit trail',
            'Predictable visitor flow with pre-registered QR passes',
            'Real-time monitoring of every barrier and guard in the facility',
            'Scales from small offices to large gated communities and events',
        ],
        'use_cases': [
            'Replace paper visitor logs at corporate offices with digital QR entry',
            'Manage multi-barrier access across large industrial or campus facilities',
            'Automate guard shift scheduling and performance tracking',
            'Enable pre-registration for events with bulk QR pass generation',
        ],
        'keywords': [
            'visitor', 'gate', 'barrier', 'access', 'guard', 'facility',
            'entry', 'qr', 'security', 'reception', 'building', 'lobby',
            'gated', 'community', 'hotel', 'event', 'parking', 'checkpoint',
        ],
    },

    # ─────────────────────────────────────────────
    # QUALITY CONTROL
    # ─────────────────────────────────────────────

    'tahaq': {
        'name': 'TAHAQ',
        'tagline': 'End-to-End Quality Control & Evaluation System',
        'category': 'Manufacturing & Quality',
        'emoji': '✅',
        'calendar_type': 'zehra',
        'target_audience': 'Manufacturing companies, quality control teams, procurement professionals, SAP users',
        'problem_solved': (
            'Quality control in manufacturing is fragmented — raw material checks, '
            'in-line process inspections, and dispatch approvals happen in silos with '
            'no unified traceability, causing production delays and compliance risks.'
        ),
        'key_features': [
            'Critical QC module for incoming raw material inspection',
            'SAP Production Order sync and validation',
            'Mandatory line clearance before sampling begins',
            'In-Line Process Check (IPC) with real-time Release/Hold/Deviation decisions',
            'Batch number generation for approved IPCs',
            'QC Lab module for full batch analysis and reporting',
            'Dispatch QC module with COA generation and final dispatch approval',
            'Auto-fetch Delivery Challan and ITR from SAP',
            'Traceable logs of all quality events and decisions',
            'Compatible with laptops and mobile devices',
            'Auto-triggers for approvals, rework, or dispatch',
            'Fully SAP-integrated with parameter-based and role-controlled access',
        ],
        'usps': [
            'End-to-end quality lifecycle from raw material to dispatch in one system',
            'Reduces inspection cycle time and manual entry errors significantly',
            'Full SAP integration with real-time audit logs and compliance visibility',
            'Ensures production only starts after validated QC release',
        ],
        'use_cases': [
            'Automate incoming raw material inspection before production starts',
            'Track batch quality through every stage from line to lab to dispatch',
            'Generate Certificates of Analysis (COA) automatically at dispatch',
            'Replace paper-based QC checklists with a fully digital, SAP-connected system',
        ],
        'keywords': [
            'quality', 'qc', 'inspection', 'manufacturing', 'sap', 'batch',
            'production', 'dispatch', 'compliance', 'audit', 'defect', 'rework',
            'coa', 'certification', 'lab', 'process check', 'ipc', 'material',
        ],
    },

    # ─────────────────────────────────────────────
    # WAREHOUSE & SUPPLY CHAIN
    # ─────────────────────────────────────────────

    'neuconnectz': {
        'name': 'NeuConnectz',
        'tagline': 'Real-Time Warehouse & Supply Chain Control System',
        'category': 'Warehouse & Supply Chain',
        'emoji': '📦',
        'calendar_type': 'zehra',
        'target_audience': 'Warehouse managers, supply chain teams, operations managers, enterprises using SAP/Oracle/Dynamics',
        'problem_solved': (
            'Warehouses suffer from inventory inaccuracies, manual tracking errors, '
            'poor ERP connectivity, and limited real-time visibility across locations, '
            'causing stock discrepancies, delays, and compliance failures.'
        ),
        'key_features': [
            'Real-time inventory traceability and stock visibility',
            'Barcode, RFID, IoT, and computer vision automation',
            'Mobile apps (Android, iOS, Web) for live stock movement',
            'Serial and batch tracking with full audit logs',
            'Multi-warehouse centralized management dashboard',
            'Automated goods receipt, transfers, and cycle counts',
            'Bi-directional ERP sync with SAP, Oracle, Microsoft Dynamics, or custom ERP',
            'Materials Management (MM): real-time stock sync and procurement automation',
            'Production Planning (PP): material issuance and production confirmations',
            'Finance & Controlling (FICO): real-time valuation and cost updates',
            'Sales & Distribution (SD): order dispatch and shipment confirmation',
            'Warehouse Management (EWM): picking optimization and end-to-end traceability',
            'Instant goods verification and digital proof of delivery',
            'Automated scanning and validation to eliminate manual errors',
        ],
        'usps': [
            'Up to 98% inventory accuracy',
            '30-40% reduction in manual warehouse labor',
            'ROI typically achieved within 12-18 months',
            'Full regulatory compliance and audit trails across all stock movements',
        ],
        'use_cases': [
            'Achieve near-perfect inventory accuracy across multiple warehouses',
            'Automate goods receipt and dispatch with barcode/RFID scanning',
            'Sync warehouse operations with SAP in real time, bidirectionally',
            'Track serial and batch items from receipt through production to delivery',
        ],
        'keywords': [
            'warehouse', 'inventory', 'stock', 'supply chain', 'erp', 'sap',
            'rfid', 'barcode', 'goods receipt', 'dispatch', 'traceability',
            'batch', 'serial', 'material', 'procurement', 'logistics', 'picking',
            'cycle count', 'oracle', 'dynamics', 'storage',
        ],
    },

    # ─────────────────────────────────────────────
    # SUPPLIER INVOICING
    # ─────────────────────────────────────────────

    'waslhub_ai': {
        'name': 'Waslhub.ai',
        'tagline': 'Intelligent Supplier Invoicing & Collaboration Platform',
        'category': 'Finance & Procurement',
        'emoji': '💼',
        'calendar_type': 'zehra',
        'target_audience': 'Enterprises, procurement teams, buyers, suppliers, finance departments',
        'problem_solved': (
            'Supplier invoicing is plagued by manual submissions, limited visibility, '
            'frequent errors, and strained buyer-supplier relationships due to lack of '
            'a unified, ERP-connected collaboration layer.'
        ),
        'key_features': [
            'PO-Based Invoice Module linking invoices directly to purchase orders',
            'Standalone Invoice Module for non-PO and service-based invoices',
            'Connects buyers and suppliers on a single cloud-based platform',
            'Direct ERP integration for seamless supplier onboarding and sync',
            'Real-time workflow transparency for invoice status and approvals',
            'Ability to review POs, submit advance claims, and track GRN status',
            'Bulk invoice and document uploads',
            'Automatic ERP synchronization for all transactions',
            'Integrated dispute management',
            'Multi-currency support',
            'Performance dashboards for buyers and suppliers',
            'Activity logs and full audit trails',
            'Delivery timeline tracking and confirmation management',
        ],
        'usps': [
            'Reduced manual effort and near-zero invoice errors',
            'Faster processing and payment cycles',
            'Full audit and compliance visibility end-to-end',
            'Improved supplier cash flow predictability',
        ],
        'use_cases': [
            'Replace email-based invoice submission with a structured digital portal',
            'Give suppliers real-time visibility into invoice approval and payment status',
            'Automate PO-to-invoice matching and ERP sync for procurement teams',
            'Handle standalone invoices for services alongside PO-based goods deliveries',
        ],
        'keywords': [
            'invoice', 'supplier', 'procurement', 'purchase order', 'po', 'erp',
            'payment', 'accounts payable', 'vendor', 'grn', 'finance', 'billing',
            'supply chain', 'b2b', 'buyer', 'dispute', 'audit', 'compliance',
        ],
    },

    # ─────────────────────────────────────────────
    # RPA & WORKFLOW AUTOMATION
    # ─────────────────────────────────────────────

    'muntq': {
        'name': 'MUNTQ',
        'tagline': 'Intelligent Low-Code Workflow Automation Platform',
        'category': 'Automation & RPA',
        'emoji': '⚙️',
        'calendar_type': 'zehra',
        'target_audience': 'Operations teams, finance departments, HR, supply chain teams, any organization with repetitive email or ERP-driven tasks',
        'problem_solved': (
            'Repetitive manual tasks, email-driven workflows, and ERP data entry consume '
            'enormous human effort, introduce errors, and slow down business processes '
            'across finance, HR, and supply chain functions.'
        ),
        'key_features': [
            'Drag-and-drop workflow designer for building automation flows without coding',
            'AI-powered data extraction from emails, PDFs, and attachments',
            'ERP API integration for end-to-end workflow automation',
            'Automated response handling via email or WhatsApp',
            '24/7 digital workforce execution with no human intervention',
            'Secure admin portal with user management and execution logs',
            'Read and interpret incoming emails with AI',
            'Convert unstructured content into validated JSON schema',
            'Execute business actions via ERP integration automatically',
            'Send automated confirmations, reports, and notifications',
        ],
        'usps': [
            'Approximately 60% reduction in manual effort',
            'Near-zero human errors in automated workflows',
            'Processing time reduced from hours to minutes',
            'Scalable across finance, HR, and supply chain without code changes',
        ],
        'use_cases': [
            'Automate email-to-ERP data entry for purchase orders and invoices',
            'Extract data from PDF attachments and trigger ERP actions automatically',
            'Replace manual report compilation with scheduled automated reports',
            'Automate WhatsApp and email responses for routine business queries',
        ],
        'keywords': [
            'automation', 'rpa', 'workflow', 'bot', 'email', 'erp', 'low-code',
            'no-code', 'manual', 'repetitive', 'process', 'digital workforce',
            'pdf extraction', 'ai extraction', 'whatsapp', 'integration',
            'finance automation', 'hr automation', 'supply chain automation',
        ],
    },

    # ─────────────────────────────────────────────
    # MAINTENANCE MANAGEMENT
    # ─────────────────────────────────────────────

    'rebootz': {
        'name': 'Rebootz',
        'tagline': 'Smart Maintenance Management & Asset Lifecycle Platform',
        'category': 'Maintenance & Asset Management',
        'emoji': '🔩',
        'calendar_type': 'zehra',
        'target_audience': 'Maintenance admins, planners, technicians, operations managers, facility teams',
        'problem_solved': (
            'Traditional maintenance is reactive and paper-based, causing unpredictable '
            'downtime, poor technician visibility, missed preventive schedules, '
            'and no data-driven insight into asset health or team performance.'
        ),
        'key_features': [
            'Reactive and corrective maintenance with breakdown order management',
            'Preventive maintenance scheduling, execution, and tracking',
            'Live asset registry with full maintenance history and metadata',
            'Skill-based technician assignment and performance monitoring',
            'Organizational hierarchy setup (Plant → Location → Section → Asset)',
            'Equipment hierarchy builder with parent-child asset linking',
            'Predictive maintenance triggers with IoT/OEE integration planned',
            'Root cause analysis dashboards and KPI reporting',
            'QR/NFC codes for instant asset information access',
            'Technician mobile app with planned work orders and digital checklists',
            'Digital job closure with photos and e-signatures',
            'Access to SOPs and digital manuals on mobile',
            'ERP integration (SAP and non-SAP)',
            'Subcontractor and partner access management',
            'Customer history, digital billing, and warranty auto-detection',
        ],
        'usps': [
            'Moves organizations from reactive to predictive maintenance',
            'Full asset lifecycle visibility from registry to overhaul',
            'Mobile-first technician app reduces paperwork and closure time',
            'SAP and non-SAP ERP integration for finance and operations alignment',
        ],
        'use_cases': [
            'Digitize breakdown reporting and corrective maintenance workflows',
            'Schedule and track preventive maintenance across all plant assets',
            'Assign technicians by skill and monitor their performance in real time',
            'Enable predictive maintenance with IoT sensor integration',
        ],
        'keywords': [
            'maintenance', 'asset', 'preventive', 'corrective', 'breakdown',
            'technician', 'plant', 'equipment', 'downtime', 'iot', 'predictive',
            'cmms', 'facility', 'repair', 'work order', 'schedule', 'overhaul',
            'sap maintenance', 'pm', 'asset management',
        ],
    },

    # ─────────────────────────────────────────────
    # AI VISION — INDUSTRY
    # ─────────────────────────────────────────────

    'verseye_industry': {
        'name': 'Verseye Industry',
        'tagline': 'AI Computer Vision for Industrial Automation & Safety',
        'category': 'AI Vision — Industry',
        'emoji': '🏭',
        'calendar_type': 'saleh',
        'target_audience': 'Industrial operations managers, safety officers, plant managers, manufacturing companies',
        'problem_solved': (
            'Traditional industrial surveillance cannot provide actionable insights, '
            'detect safety violations in real time, or automate quality and process '
            'monitoring, leading to accidents, defects, and inefficiencies.'
        ),
        'key_features': [
            'Real-time production monitoring and cycle time analysis',
            'Automatic defect detection and quality control using computer vision',
            'PPE compliance monitoring (hard hats, vests, safety gear)',
            'Hazard zone monitoring and intrusion detection',
            'Worker and equipment utilization heat maps',
            'Workflow optimization and bottleneck detection',
            'Predictive maintenance scheduling based on visual signals',
            'Object detection, tracking, and activity recognition',
            'Digital twin simulation of production lines',
            'Process cycle analysis and idle time monitoring',
            'Real-time analytics, alerts, and automated reporting dashboards',
            'Scalable deployment across multiple cameras and facilities',
            'SAP Gold Partner integration',
        ],
        'usps': [
            'Transforms any existing camera into an intelligent industrial sensor',
            'Detects safety violations and quality defects in real time',
            'Extends beyond surveillance to full business intelligence',
            'No new camera infrastructure required in most deployments',
        ],
        'use_cases': [
            'Monitor PPE compliance across factory floors automatically',
            'Detect production line bottlenecks and idle time with AI analysis',
            'Automate defect detection and quality inspection using existing cameras',
            'Receive instant alerts for hazard zone intrusions or safety violations',
        ],
        'keywords': [
            'computer vision', 'ai vision', 'surveillance', 'industrial', 'factory',
            'ppe', 'safety', 'defect', 'quality', 'production', 'camera',
            'monitoring', 'detection', 'automation', 'plant', 'manufacturing',
            'idle time', 'bottleneck', 'predictive', 'heat map',
        ],
    },

    # ─────────────────────────────────────────────
    # AI VISION — RETAIL
    # ─────────────────────────────────────────────

    'verseye_retail': {
        'name': 'Verseye Retail',
        'tagline': 'AI Computer Vision for Retail Analytics & Store Intelligence',
        'category': 'AI Vision — Retail',
        'emoji': '🛍️',
        'calendar_type': 'saleh',
        'target_audience': 'Retail store owners, operations managers, merchandising teams, loss prevention teams',
        'problem_solved': (
            'Retailers lack real-time visibility into customer behavior, shelf health, '
            'queue management, and inventory accuracy, leading to poor customer experience, '
            'lost sales, and shrinkage.'
        ),
        'key_features': [
            'Customer footfall tracking and occupancy analytics',
            'Queue length and service desk waiting time monitoring',
            'Shelf health monitoring: gaps, empty facings, wrong placement detection',
            'Item scanning confidence scoring and unscanned item detection',
            'Customer demographics and sentiment analysis (gender, age, mood)',
            'Staff on-floor monitoring and idle staff detection',
            'Parking occupancy and curbside arrival tracking',
            'Safety and security: loitering, spill detection, restricted area intrusion',
            'Product planogram compliance and restock event tracking',
            'Transaction analytics and POS zone sentiment',
            'Live video feed with KPI overlays',
            'Automated daily performance reports',
            'Integration with SAP and OBS platforms',
        ],
        'usps': [
            'Turns every retail camera into a revenue-generating analytics tool',
            'Real-time shelf health alerts prevent lost sales from empty shelves',
            '360-degree view of store operations from a single dashboard',
            'Combines security, merchandising, and customer analytics in one platform',
        ],
        'use_cases': [
            'Monitor shelf stock levels and wrong product placement in real time',
            'Reduce checkout queue times with live service desk analytics',
            'Analyze customer demographics to optimize store layout and promotions',
            'Detect shoplifting attempts and unauthorized area intrusions automatically',
        ],
        'keywords': [
            'retail', 'store', 'shelf', 'inventory', 'footfall', 'customer',
            'queue', 'checkout', 'planogram', 'loss prevention', 'shrinkage',
            'merchandising', 'analytics', 'camera', 'vision', 'pos',
            'demographics', 'sentiment', 'occupancy', 'staff',
        ],
    },

    # ─────────────────────────────────────────────
    # AI VISION — SAFETY
    # ─────────────────────────────────────────────

    'verseye_safety': {
        'name': 'Verseye Safety',
        'tagline': 'AI-Powered Workplace Safety Monitoring & Compliance',
        'category': 'AI Vision — Safety',
        'emoji': '🦺',
        'calendar_type': 'saleh',
        'target_audience': 'Safety officers, HSE managers, industrial facility managers, construction site managers',
        'problem_solved': (
            'Workplace safety violations, PPE non-compliance, and hazardous events '
            'often go undetected until accidents occur. Manual safety audits are '
            'infrequent, inconsistent, and cannot scale across large facilities.'
        ),
        'key_features': [
            'Real-time PPE compliance detection (helmets, vests, gloves, masks)',
            'Hazard zone monitoring with instant intrusion alerts',
            'Fall detection and near-fall incident monitoring',
            'Fire and smoke detection via visual analysis',
            'Restricted area access violation detection',
            'Abandoned object and obstruction detection',
            'Automated safety compliance reports and audit logs',
            'Alert escalation to supervisors in real time',
            'Works with existing camera infrastructure',
            'Dashboard with safety KPIs and violation trends',
            'Integrates with broader Verseye platform for unified monitoring',
        ],
        'usps': [
            'Continuous 24/7 safety monitoring without human supervisors',
            'Instant violation alerts reduce incident response time dramatically',
            'Works on existing camera infrastructure with no hardware changes',
            'Automated compliance reports replace manual safety audits',
        ],
        'use_cases': [
            'Enforce PPE compliance across all zones of a factory or construction site',
            'Receive instant alerts when workers enter restricted or hazardous zones',
            'Generate automated safety compliance reports for regulatory submissions',
            'Monitor multiple sites from a central safety dashboard',
        ],
        'keywords': [
            'safety', 'ppe', 'compliance', 'hse', 'hazard', 'workplace',
            'hard hat', 'helmet', 'vest', 'gloves', 'fire', 'smoke',
            'fall', 'accident', 'violation', 'restricted', 'camera', 'vision',
            'construction', 'industrial safety', 'audit',
        ],
    },

}

# ─────────────────────────────────────────────────────────────────────────────
# PRODUCT CATEGORIES — used for UI grouping and display
# ─────────────────────────────────────────────────────────────────────────────

PRODUCT_CATEGORIES = {
    'HR & Recruitment': ['xource_ai'],
    'Field Service Management': ['fieldsteps'],
    'Operations & Workflow': ['connect_qbs'],
    'Security & Identity': ['lockkeyz'],
    'Security & Facilities': ['oakenpass'],
    'Manufacturing & Quality': ['tahaq'],
    'Warehouse & Supply Chain': ['neuconnectz'],
    'Finance & Procurement': ['waslhub_ai'],
    'Automation & RPA': ['muntq'],
    'Maintenance & Asset Management': ['rebootz'],
    'AI Vision — Industry': ['verseye_industry'],
    'AI Vision — Retail': ['verseye_retail'],
    'AI Vision — Safety': ['verseye_safety'],
}

# ─────────────────────────────────────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────────────────────────────────────

def get_product(key: str) -> dict:
    """Return product dict by key, or None if not found."""
    return PRODUCTS.get(key)


def get_all_product_keys() -> list:
    """Return list of all product keys."""
    return list(PRODUCTS.keys())


def get_products_by_calendar(calendar_type: str) -> list:
    """Return list of product keys that book to the given calendar type."""
    return [k for k, v in PRODUCTS.items() if v.get('calendar_type') == calendar_type]


def get_product_summary(key: str) -> str:
    """
    Return a short formatted summary of a product for display in chat.
    Used when the bot lists products for the user.
    """
    p = PRODUCTS.get(key)
    if not p:
        return ''
    return f"{p['emoji']} **{p['name']}** — {p['tagline']}"


def get_product_full_context(key: str) -> str:
    """
    Return full formatted product context string for injection into Groq prompt.
    Used for answering detailed product questions accurately.
    """
    p = PRODUCTS.get(key)
    if not p:
        return ''

    features = '\n'.join(f"  - {f}" for f in p['key_features'])
    usps = '\n'.join(f"  - {u}" for u in p['usps'])
    use_cases = '\n'.join(f"  - {u}" for u in p['use_cases'])

    return f"""
PRODUCT: {p['name']}
TAGLINE: {p['tagline']}
CATEGORY: {p['category']}
TARGET AUDIENCE: {p['target_audience']}

PROBLEM IT SOLVES:
{p['problem_solved']}

KEY FEATURES:
{features}

UNIQUE SELLING POINTS:
{usps}

USE CASES:
{use_cases}
""".strip()