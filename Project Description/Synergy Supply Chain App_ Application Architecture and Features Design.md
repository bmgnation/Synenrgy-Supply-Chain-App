
## Synergy Supply Chain App: Application Architecture and Features Design

### 1. User Roles and Permissions

The Synergy Supply Chain App will cater to different types of users, each with specific needs and access levels. Defining clear roles and permissions is crucial for security, data integrity, and a streamlined user experience. The proposed roles are:

#### a. Administrator (Admin)

*   **Description:** The highest level of access, responsible for overall system management, configuration, and oversight.
*   **Key Permissions:**
    *   Full access to all data (buyers, sellers, deals, documents, leads).
    *   User management (add, edit, delete users; assign roles).
    *   System configuration (integrations, settings, master data).
    *   View all reports and analytics.
    *   Override or modify any deal status or information.
    *   Manage document templates.
    *   Audit logs and system activity monitoring.

#### b. Broker Partner

*   **Description:** External partners who bring in buyers and offers, and manage their own deal pipeline within the system.
*   **Key Permissions:**
    *   Create and manage their own buyer and seller profiles.
    *   Upload and manage ICPO offers and related documents.
    *   View and track the status of their submitted deals.
    *   Communicate with internal team members regarding their deals.
    *   Access Platts benchmark prices.
    *   Submit leads from external sources (e.g., Global Buyers Online).
    *   Initiate due diligence requests for their buyers/sellers.
    *   View reports related to their own deal performance.
    *   Limited access to other broker partners' data (e.g., only aggregated, anonymized data for market insights).

#### c. Internal Sales/Deal Manager

*   **Description:** Internal team members responsible for managing deals, communicating with broker partners, and progressing deals through the pipeline.
*   **Key Permissions:**
    *   View and manage all deals (including those submitted by broker partners).
    *   Update deal statuses and details.
    *   Communicate with buyers, sellers, and broker partners within the app.
    *   Access and manage all uploaded documents.
    *   Initiate and track due diligence processes.
    *   Access Platts benchmark prices.
    *   Manage leads from all sources.
    *   Generate and view comprehensive reports.
    *   Assign deals to specific broker partners or internal team members.

#### d. Buyer/Seller (Limited Access)

*   **Description:** External parties (buyers and sellers) who can log in to view the status of their specific deals and communicate with the deal managers.
*   **Key Permissions:**
    *   View the status and details of their own active deals.
    *   Access documents relevant to their deals (e.g., ICPO, CPA).
    *   Communicate with the assigned internal sales/deal manager or broker partner.
    *   Limited profile management (e.g., update contact information).
    *   No access to other deals or sensitive internal information.

### 2. Data Models

Effective data modeling is fundamental to the app's functionality and scalability. The core entities and their relationships are outlined below:

#### a. User Model

*   `user_id` (Primary Key)
*   `username`
*   `password_hash`
*   `email`
*   `role` (Admin, Broker Partner, Internal Sales/Deal Manager, Buyer/Seller)
*   `company_id` (Foreign Key to Company Model, if applicable)
*   `created_at`
*   `updated_at`

#### b. Company Model

*   `company_id` (Primary Key)
*   `company_name`
*   `company_type` (Buyer, Seller, Broker, Other)
*   `address`
*   `contact_person`
*   `contact_email`
*   `contact_phone`
*   `country`
*   `due_diligence_status` (e.g., Pending, Approved, Rejected)
*   `created_at`
*   `updated_at`

#### c. Deal Model

*   `deal_id` (Primary Key)
*   `deal_name` (e.g., Jet A1 - Buyer X)
*   `status` (e.g., ICOP Submitted, Pending, CPA Approved, Completed, Cancelled)
*   `broker_partner_id` (Foreign Key to User Model - Broker Partner)
*   `internal_manager_id` (Foreign Key to User Model - Internal Sales/Deal Manager)
*   `buyer_company_id` (Foreign Key to Company Model - Buyer)
*   `seller_company_id` (Foreign Key to Company Model - Seller)
*   `product_type` (e.g., Jet A1, EN590, D6)
*   `quantity`
*   `unit` (e.g., MT, Liters)
*   `buy_requirement` (e.g., TANK TO TANK, CIF, VOPAK)
*   `port_of_sale`
*   `additional_details` (Text field for notes)
*   `created_at`
*   `updated_at`
*   `last_status_update`

#### d. ICPO/Offer Model

*   `icpo_id` (Primary Key)
*   `deal_id` (Foreign Key to Deal Model)
*   `offer_date`
*   `product_details`
*   `quantity`
*   `price`
*   `terms_and_conditions`
*   `document_id` (Foreign Key to Document Model for the ICPO document)
*   `status` (e.g., Submitted, Reviewed, Accepted, Rejected)
*   `created_at`
*   `updated_at`

#### e. Document Model

*   `document_id` (Primary Key)
*   `deal_id` (Foreign Key to Deal Model)
*   `document_type` (e.g., ICPO, CPA, KYC, TSR, TSA, LOI, POF)
*   `file_name`
*   `file_path` (Storage location)
*   `uploaded_by` (Foreign Key to User Model)
*   `upload_date`
*   `description`
*   `version`

#### f. Lead Model

*   `lead_id` (Primary Key)
*   `source` (e.g., Global Buyers Online, Direct Email)
*   `email_content` (Raw email content, if applicable)
*   `extracted_product`
*   `extracted_quantity`
*   `extracted_buyer_info`
*   `status` (e.g., New, Contacted, Converted to Deal, Rejected)
*   `assigned_to` (Foreign Key to User Model - Internal Sales/Deal Manager)
*   `created_at`
*   `updated_at`

#### g. Due Diligence Request Model

*   `dd_request_id` (Primary Key)
*   `company_id` (Foreign Key to Company Model - Buyer or Seller)
*   `requested_by` (Foreign Key to User Model)
*   `request_date`
*   `status` (e.g., Submitted, In Progress, Completed, Failed)
*   `report_document_id` (Foreign Key to Document Model for the DD report)
*   `notes`
*   `created_at`
*   `updated_at`

#### h. Platts Price Model

*   `price_id` (Primary Key)
*   `product_type` (e.g., Brent, WTI, Jet A1, EN590)
*   `price`
*   `unit`
*   `currency`
*   `date`
*   `source` (e.g., Platts, Argus)
*   `created_at`

### 3. Core Functionalities

The application will provide the following core functionalities:

#### a. User Authentication and Authorization

*   Secure login and registration for all user roles.
*   Role-based access control to ensure users only access features and data relevant to their permissions.
*   Password management (reset, change).

#### b. Dashboard and Overview

*   Personalized dashboards for each user role, displaying relevant metrics and quick links.
*   Admins: System-wide overview, user activity, overall deal pipeline.
*   Broker Partners: Their active deals, lead conversion rates, offer statuses.
*   Internal Sales/Deal Managers: Assigned deals, new leads, pending due diligence requests.
*   Buyers/Sellers: Status of their specific deals.

#### c. Supplier and Seller Information Management

*   Dedicated modules for creating, viewing, editing, and searching supplier and seller profiles.
*   Capture comprehensive company details, contact information, and historical performance.
*   Link companies to deals and due diligence requests.

#### d. ICPO Offer Management

*   **Offer Creation:** Broker partners can easily create and submit ICPO offers with structured data fields (product, quantity, price, terms).
*   **Document Upload:** Ability to attach the actual ICPO document and other supporting files (e.g., LOI, POF).
*   **Status Tracking:** Track the lifecycle of an offer from submission to acceptance or rejection.
*   **Internal Review:** Internal team can review, comment on, and approve/reject offers.

#### e. Document Management System

*   Centralized repository for all deal-related documents (ICPO, CPA, KYC, TSR, TSA, etc.).
*   Version control for documents.
*   Secure storage and access control based on user roles and deal permissions.
*   Ability to upload, download, and preview documents.
*   Categorization and tagging of documents for easy retrieval.

#### f. Lead Management

*   **Email Integration:** A mechanism to automatically ingest leads from email (e.g., from Global Buyers Online subscriptions). This might involve an email parsing service or a dedicated email inbox monitored by the app.
*   **Lead Qualification:** Tools for internal sales/deal managers to qualify leads, assign them, and convert them into deals.
*   **Lead Tracking:** Track lead status (new, contacted, qualified, converted, rejected).

#### g. Due Diligence Integration

*   **Request Initiation:** Internal users and broker partners can initiate due diligence requests for buyers/sellers.
*   **Status Tracking:** Track the progress of due diligence requests.
*   **Report Storage:** Upload and link due diligence reports to company profiles.
*   **Integration with WEC:** While direct API integration might not be immediately feasible, the system will facilitate the manual workflow (e.g., generating a request form, tracking submission, and uploading the received report).

#### h. Platts Benchmark Prices

*   **Display Module:** A dedicated section to display real-time or near real-time Platts benchmark prices for various fuels (Jet A1, EN590, D6, etc.).
*   **Data Feed Integration:** Integrate with a data provider (e.g., Global Oil & Gas Trading or direct Platts/Argus feed) to automatically update prices.
*   **Historical Data:** Option to view historical price trends.

#### i. Deal Flow Ecosystem (Project Management Tool)

*   **Centralized Deal View:** A comprehensive view of all active deals, allowing filtering, sorting, and searching.
*   **Communication Hub:** In-app messaging or chat functionality for buyers, sellers, broker partners, and internal teams to communicate securely about specific deals.
*   **Activity Log:** A chronological log of all actions and communications related to a deal.
*   **Task Management:** Basic task assignment and tracking within deals (e.g., 


 "follow up on KYC," "send ICPO").
*   **Reporting and Analytics:** Generate reports on deal pipeline, conversion rates, average deal size, and other key performance indicators.

#### j. Notifications and Alerts

*   Configurable notifications for status changes, new leads, document uploads, and communication.
*   In-app notifications, email alerts, and potentially SMS.

This detailed design outlines the foundational elements for the Synergy Supply Chain App, addressing the user's requirements and leveraging the analysis of the existing system and potential integrations. The next phase will involve creating detailed technical specifications based on this design.

