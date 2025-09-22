
## Synergy Supply Chain App: Detailed Technical Specifications

### 1. API Specifications for Integrations

This section details the proposed API specifications for integrating with external services. Given the limited or non-existent public APIs for the identified services, these specifications will outline the ideal integration approach and, where necessary, fallback to manual or semi-automated processes.

#### a. Global Buyers Online (Lead Integration)

*   **Integration Challenge:** As identified in Phase 2, Global Buyers Online does not appear to offer a public API for lead retrieval. Leads are primarily delivered via email subscriptions.
*   **Proposed Solution: Email Parsing Service**
    *   **Mechanism:** Implement a dedicated email parsing service that monitors a specific inbox (e.g., `leads@synergyapp.com`) where Global Buyers Online subscription emails are forwarded.
    *   **Technology:** A Python-based service utilizing libraries for email processing (e.g., `email` module, `BeautifulSoup` for HTML parsing) to extract structured data from the email body.
    *   **Data Extraction:** The service will identify and extract key lead information such as:
        *   Product/Buy Requirement (e.g., Jet A1, EN590)
        *   Quantity (if specified)
        *   Buyer Contact Information (name, company, country, email, phone - if available in the email content)
        *   Date of Lead
        *   Original Email Content (stored for reference)
    *   **Workflow:**
        1.  Global Buyers Online sends a new lead email to the designated inbox.
        2.  The email parsing service retrieves the email.
        3.  The service parses the email content, extracts relevant data, and creates a new entry in the `Lead Model` (as defined in Phase 3).
        4.  If parsing fails or data is incomplete, the original email is flagged for manual review.
        5.  Notifications are triggered for internal sales/deal managers about new leads.
    *   **API Endpoint (Internal):** An internal API endpoint will be exposed by the email parsing service to allow the main Synergy App to ingest the parsed lead data.
        *   **Endpoint:** `POST /api/leads/ingest`
        *   **Request Body (JSON):**
            ```json
            {
                "source": "Global Buyers Online",
                "email_content": "...full raw email content...",
                "extracted_product": "Jet A1",
                "extracted_quantity": "50000 MT",
                "extracted_buyer_info": {
                    "name": "John Doe",
                    "company": "ABC Corp",
                    "email": "john.doe@example.com",
                    "country": "USA"
                },
                "lead_date": "2025-08-28T10:00:00Z"
            }
            ```
        *   **Response:** `201 Created` on success, `400 Bad Request` on failure.

#### b. World Energy Consultants (Due Diligence Integration)

*   **Integration Challenge:** No public API for automated due diligence requests or report retrieval. Interaction is likely service-based and manual.
*   **Proposed Solution: Semi-Automated Workflow with Manual Intervention**
    *   **Mechanism:** The Synergy App will facilitate the initiation of due diligence requests and the storage of results, but the actual interaction with World Energy Consultants will involve manual steps.
    *   **Workflow:**
        1.  **Request Initiation (App Side):** Internal users or broker partners initiate a due diligence request within the Synergy App, providing necessary company details (from the `Company Model`).
        2.  **Form Generation/Data Export:** The app can generate a pre-filled form or export relevant company data that can be easily sent to World Energy Consultants.
        3.  **Manual Submission:** The user manually submits the request to World Energy Consultants (e.g., via email, their website portal, or direct contact).
        4.  **Status Tracking (App Side):** The `Due Diligence Request Model` in the app will track the status (e.g., `Submitted`, `In Progress`, `Completed`, `Failed`).
        5.  **Report Upload:** Once World Energy Consultants provides the due diligence report, the user manually uploads it to the Synergy App, linking it to the relevant `Company Model` and `Due Diligence Request Model` via the `Document Model`.
        6.  **Notification:** Notifications are sent to relevant users upon report upload and status changes.
    *   **API Endpoint (Internal for Status/Report Update):**
        *   **Endpoint:** `PUT /api/due-diligence/{dd_request_id}/status`
        *   **Request Body (JSON):**
            ```json
            {
                "status": "Completed",
                "report_document_id": "[document_id_of_uploaded_report]",
                "notes": "Report received and uploaded."
            }
            ```
        *   **Response:** `200 OK` on success, `404 Not Found` if `dd_request_id` does not exist.

#### c. Global Oil & Gas Trading (Platts Pricing Integration)

*   **Integration Challenge:** No public API for real-time Platts pricing. Data is likely available via a paid subscription or partnership.
*   **Proposed Solution: External Data Feed Integration**
    *   **Mechanism:** Assume a commercial agreement is established with Global Oil & Gas Trading (or directly with Platts/Argus) that provides access to a data feed (e.g., REST API, FTP, WebSocket).
    *   **Technology:** The Synergy App will implement a dedicated service to consume this external data feed.
    *   **Data Points:** The integration will focus on retrieving:
        *   Product Type (e.g., Brent, WTI, Jet A1, EN590)
        *   Price
        *   Unit (e.g., barrel, MT)
        *   Currency
        *   Timestamp of Price
        *   Source (Platts, Argus, etc.)
    *   **Workflow:**
        1.  The external data provider makes updated Platts pricing data available.
        2.  The Synergy App's pricing service periodically (e.g., hourly, daily) fetches the latest data from the external feed.
        3.  The fetched data is stored in the `Platts Price Model`.
        4.  The app's UI displays the latest prices from this model.
        5.  Historical data can be queried from the `Platts Price Model`.
    *   **API Endpoint (External - Example based on common data feed patterns):**
        *   **Endpoint:** `GET /api/v1/prices?product=JetA1&date=latest` (Example for a REST API)
        *   **Authentication:** API Key or OAuth token (details depend on the provider).
        *   **Response Body (JSON - Example):**
            ```json
            {
                "product": "Jet A1",
                "price": 850.50,
                "unit": "MT",
                "currency": "USD",
                "timestamp": "2025-08-28T11:30:00Z",
                "source": "Platts"
            }
            ```
    *   **Internal API Endpoint (for App Consumption):** The Synergy App will expose an internal API for its frontend to retrieve Platts pricing data.
        *   **Endpoint:** `GET /api/prices/current`
        *   **Response Body (JSON):** List of current prices for all tracked products.

### 2. Database Schema

This section provides a more detailed look at the database schema based on the data models defined in Phase 3. The schema will be implemented using a relational database (e.g., PostgreSQL) for its robustness, ACID compliance, and support for complex queries.

#### a. `users` Table

```sql
CREATE TABLE users (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    role VARCHAR(50) NOT NULL CHECK (role IN (
        'Admin', 'Broker Partner', 'Internal Sales/Deal Manager', 'Buyer/Seller'
    )),
    company_id UUID REFERENCES companies(company_id) ON DELETE SET NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_role ON users(role);
CREATE INDEX idx_users_company_id ON users(company_id);
```

#### b. `companies` Table

```sql
CREATE TABLE companies (
    company_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    company_name VARCHAR(255) NOT NULL,
    company_type VARCHAR(50) NOT NULL CHECK (company_type IN (
        'Buyer', 'Seller', 'Broker', 'Other'
    )),
    address TEXT,
    contact_person VARCHAR(255),
    contact_email VARCHAR(255),
    contact_phone VARCHAR(50),
    country VARCHAR(100),
    due_diligence_status VARCHAR(50) CHECK (due_diligence_status IN (
        'Pending', 'Approved', 'Rejected', 'N/A'
    )) DEFAULT 'N/A',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_companies_type ON companies(company_type);
CREATE INDEX idx_companies_dd_status ON companies(due_diligence_status);
```

#### c. `deals` Table

```sql
CREATE TABLE deals (
    deal_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deal_name VARCHAR(255) NOT NULL,
    status VARCHAR(50) NOT NULL CHECK (status IN (
        'ICOP Submitted', 'Pending', 'CPA Approved', 'Completed', 'Cancelled',
        'DID NOT PASS Due Diligence', 'CPA NOT APPROVED', 'NO DEAL',
        'ICPO SUBMITTED but on hold', 'TED'
    )),
    broker_partner_id UUID REFERENCES users(user_id) ON DELETE SET NULL,
    internal_manager_id UUID REFERENCES users(user_id) ON DELETE SET NULL,
    buyer_company_id UUID REFERENCES companies(company_id) ON DELETE CASCADE NOT NULL,
    seller_company_id UUID REFERENCES companies(company_id) ON DELETE CASCADE NOT NULL,
    product_type VARCHAR(100) NOT NULL,
    quantity DECIMAL(18, 4),
    unit VARCHAR(20),
    buy_requirement TEXT,
    port_of_sale VARCHAR(255),
    additional_details TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    last_status_update TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_deals_status ON deals(status);
CREATE INDEX idx_deals_broker_id ON deals(broker_partner_id);
CREATE INDEX idx_deals_internal_manager_id ON deals(internal_manager_id);
CREATE INDEX idx_deals_buyer_id ON deals(buyer_company_id);
CREATE INDEX idx_deals_seller_id ON deals(seller_company_id);
```

#### d. `icpo_offers` Table

```sql
CREATE TABLE icpo_offers (
    icpo_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deal_id UUID REFERENCES deals(deal_id) ON DELETE CASCADE NOT NULL,
    offer_date DATE NOT NULL,
    product_details TEXT NOT NULL,
    quantity DECIMAL(18, 4) NOT NULL,
    price DECIMAL(18, 4),
    terms_and_conditions TEXT,
    document_id UUID REFERENCES documents(document_id) ON DELETE SET NULL,
    status VARCHAR(50) NOT NULL CHECK (status IN (
        'Submitted', 'Reviewed', 'Accepted', 'Rejected'
    )),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_icpo_offers_deal_id ON icpo_offers(deal_id);
```

#### e. `documents` Table

```sql
CREATE TABLE documents (
    document_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deal_id UUID REFERENCES deals(deal_id) ON DELETE CASCADE,
    document_type VARCHAR(50) NOT NULL CHECK (document_type IN (
        'ICPO', 'CPA', 'KYC', 'TSR', 'TSA', 'LOI', 'POF', 'Due Diligence Report', 'Other'
    )),
    file_name VARCHAR(255) NOT NULL,
    file_path TEXT NOT NULL, -- S3 URL or local path
    uploaded_by UUID REFERENCES users(user_id) ON DELETE SET NULL,
    upload_date TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    description TEXT,
    version INT DEFAULT 1,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_documents_deal_id ON documents(deal_id);
CREATE INDEX idx_documents_type ON documents(document_type);
```

#### f. `leads` Table

```sql
CREATE TABLE leads (
    lead_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source VARCHAR(100) NOT NULL,
    email_content TEXT,
    extracted_product VARCHAR(255),
    extracted_quantity TEXT, -- Stored as text due to varied formats
    extracted_buyer_info JSONB, -- Store as JSONB for flexible buyer details
    status VARCHAR(50) NOT NULL CHECK (status IN (
        'New', 'Contacted', 'Qualified', 'Converted to Deal', 'Rejected'
    )),
    assigned_to UUID REFERENCES users(user_id) ON DELETE SET NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_leads_status ON leads(status);
CREATE INDEX idx_leads_assigned_to ON leads(assigned_to);
```

#### g. `due_diligence_requests` Table

```sql
CREATE TABLE due_diligence_requests (
    dd_request_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    company_id UUID REFERENCES companies(company_id) ON DELETE CASCADE NOT NULL,
    requested_by UUID REFERENCES users(user_id) ON DELETE SET NULL,
    request_date TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50) NOT NULL CHECK (status IN (
        'Submitted', 'In Progress', 'Completed', 'Failed'
    )),
    report_document_id UUID REFERENCES documents(document_id) ON DELETE SET NULL,
    notes TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_dd_requests_company_id ON due_diligence_requests(company_id);
CREATE INDEX idx_dd_requests_status ON due_diligence_requests(status);
```

#### h. `platts_prices` Table

```sql
CREATE TABLE platts_prices (
    price_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_type VARCHAR(100) NOT NULL,
    price DECIMAL(18, 4) NOT NULL,
    unit VARCHAR(20) NOT NULL,
    currency VARCHAR(10) NOT NULL,
    date TIMESTAMP WITH TIME ZONE NOT NULL,
    source VARCHAR(100) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_platts_prices_product_date ON platts_prices(product_type, date);
CREATE INDEX idx_platts_prices_product ON platts_prices(product_type);
```

### 3. Technology Stack

This section outlines the recommended technology stack for developing the Synergy Supply Chain App, chosen for its robustness, scalability, and developer-friendliness.

#### a. Backend

*   **Language:** Python
*   **Framework:** Flask or FastAPI
    *   **Rationale:** Both are lightweight and flexible Python web frameworks suitable for building APIs and web applications. FastAPI is particularly well-suited for building high-performance APIs with automatic interactive API documentation (Swagger UI/OpenAPI).
*   **Database:** PostgreSQL
    *   **Rationale:** A powerful, open-source relational database known for its reliability, data integrity, and advanced features (e.g., JSONB support for `extracted_buyer_info` in the `leads` table).
*   **ORM (Object-Relational Mapper):** SQLAlchemy
    *   **Rationale:** Provides a flexible and powerful way to interact with the database using Python objects, abstracting away raw SQL.
*   **Authentication/Authorization:** JWT (JSON Web Tokens) for API authentication, integrated with role-based access control (RBAC) logic within the application.
*   **Email Parsing:** Custom Python service using `email` and `BeautifulSoup` libraries.
*   **Task Queues (for background tasks):** Celery with Redis or RabbitMQ
    *   **Rationale:** For handling asynchronous tasks like email parsing, external data fetching (Platts prices), and notifications, to avoid blocking the main application.

#### b. Frontend

*   **Framework:** React.js
    *   **Rationale:** A popular JavaScript library for building user interfaces, known for its component-based architecture, reusability, and strong community support. It's ideal for building complex, interactive single-page applications.
*   **State Management:** Redux or React Context API
    *   **Rationale:** For managing the application's state in a predictable manner.
*   **Styling:** Tailwind CSS or Material-UI
    *   **Rationale:** Tailwind CSS for utility-first CSS framework for rapid UI development, or Material-UI for pre-built, customizable UI components following Material Design guidelines.
*   **Charting Library:** Chart.js or Recharts
    *   **Rationale:** For visualizing Platts pricing trends and other analytical data.
*   **Build Tool:** Webpack or Vite
    *   **Rationale:** For bundling frontend assets.

#### c. Deployment Environment

*   **Cloud Provider:** AWS, Google Cloud Platform (GCP), or Azure
    *   **Rationale:** Provides scalable infrastructure for hosting the backend API, database, and frontend application.
*   **Containerization:** Docker
    *   **Rationale:** For packaging the application and its dependencies into portable containers, ensuring consistent environments across development, testing, and production.
*   **Orchestration:** Kubernetes (for larger deployments) or simpler container services (e.g., AWS ECS, Google Cloud Run) for smaller/initial deployments.
*   **Object Storage:** AWS S3, Google Cloud Storage, or Azure Blob Storage
    *   **Rationale:** For storing documents (ICPO, KYC, DD reports) securely and scalably.

### 4. Development Roadmap

This section outlines a phased approach to the development of the Synergy Supply Chain App, prioritizing core functionalities and iterative delivery.

#### Phase 1: Core Backend & Authentication (Estimated: 4-6 weeks)

*   Set up project structure and development environment.
*   Implement User Authentication and Authorization (Login, Registration, RBAC).
*   Develop core API endpoints for User, Company, and Deal management (CRUD operations).
*   Set up PostgreSQL database and SQLAlchemy ORM.
*   Implement basic document upload/download functionality to object storage.
*   Develop internal API for lead ingestion.
*   Initial unit and integration tests.

#### Phase 2: Frontend Dashboard & Deal Management (Estimated: 6-8 weeks)

*   Develop React.js frontend application.
*   Implement user dashboards for Admin, Broker Partner, and Internal Sales/Deal Manager roles.
*   Build Deal Management UI (list view, detail view, filtering, sorting).
*   Integrate frontend with backend APIs for User, Company, and Deal data.
*   Implement document viewing and uploading within the Deal Management module.

#### Phase 3: ICPO, Lead, and Due Diligence Modules (Estimated: 6-8 weeks)

*   Develop ICPO Offer Management module (creation, tracking, document linking).
*   Implement Email Parsing Service for Global Buyers Online leads.
*   Build Lead Management UI (ingestion, qualification, assignment, conversion).
*   Develop Due Diligence Request module (initiation, status tracking, report upload).
*   Integrate with internal APIs for ICPO, Lead, and Due Diligence data.

#### Phase 4: Platts Pricing & Communication (Estimated: 4-6 weeks)

*   Develop Platts Pricing module (data fetching service, display UI).
*   Integrate with external Platts data feed (assuming commercial agreement).
*   Implement in-app communication/chat functionality for deals.
*   Develop notification system (in-app, email).
*   Implement basic reporting and analytics features.

#### Phase 5: Refinement, Testing & Deployment (Estimated: 3-4 weeks)

*   Comprehensive testing (unit, integration, end-to-end, security, performance).
*   Bug fixing and performance optimization.
*   User Acceptance Testing (UAT) with key stakeholders.
*   Deployment to production environment.
*   User training and documentation.

#### Ongoing:

*   Maintenance and support.
*   Feature enhancements based on user feedback.
*   Monitoring and performance tuning.

This roadmap provides a structured approach to development, allowing for iterative delivery and continuous feedback. The estimated timelines are approximate and can vary based on team size, complexity of features, and unforeseen challenges.

