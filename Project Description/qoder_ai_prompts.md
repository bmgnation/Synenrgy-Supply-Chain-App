# Qoder AI Prompts for Synergy Supply Chain Ecosystem

This document outlines enhanced and atomic AI prompts specifically designed for the Qoder Agentic Coding Platform. These prompts are crafted to leverage Qoder's capabilities for spec-driven development, deep codebase understanding, and tool integration to build the Synergy Supply Chain App (frontend and backend), its associated website, and enable real-time data updates and cross-platform app generation.

## General Prompting Guidelines for Qoder

When interacting with Qoder, adhere to the following principles to ensure optimal results:

*   **Be Explicit and Detailed:** Treat each prompt as a precise specification. Avoid ambiguity. Clearly define requirements, desired outcomes, and constraints.
*   **Leverage Context:** Qoder understands the entire codebase. Refer to existing files, modules, or architectural patterns when making modifications or additions.
*   **Specify Tools and Integrations:** Explicitly mention any third-party APIs or services to be integrated (e.g., Twilio, SendGrid, OpenAI, Calendly/Cronofy, BoldSign/DocuSign). Qoder's MCP integration allows it to utilize these.
*   **Define Data Models:** Provide clear definitions for data structures, including fields, types, and relationships, especially for new features.
*   **Outline API Endpoints:** For backend development, specify the HTTP methods, routes, request/response formats, and expected behavior for each API endpoint.
*   **Describe UI/UX Components:** For frontend development, describe the visual layout, interactive elements, and user flows. Refer to `ui_ux_sketches.md` for visual guidance.
*   **Prioritize Atomic Tasks:** Break down complex features into smaller, manageable tasks that can be addressed by individual prompts. This facilitates iterative development and debugging.
*   **Specify Testing Requirements:** Include instructions for unit tests, integration tests, and end-to-end tests to ensure code quality and functionality.
*   **Handle Error Cases:** Describe how the application should behave in various error scenarios.

---

## Phase 1: Synergy Supply Chain App Backend Development Prompts

**Objective:** Develop a robust Flask backend for the Synergy Supply Chain App, including core CRUD functionalities, user authentication (placeholder), and integration points for external APIs (Platts, Calendar, AI Assistant, E-Signature, Messaging).

### Prompt 1.1: Initialize Flask Backend and Core Structure

**Context:** Starting a new Flask project. The project will serve as the API for a React frontend and will integrate with various external services. The database will initially be SQLite, but should be designed for easy migration to PostgreSQL.

**Task:**

```
Qoder, initialize a new Flask backend project named 'synergy-backend'. Configure it with a `src` directory containing `main.py`, `config.py`, `models/`, `routes/`, and `services/` subdirectories. Set up SQLAlchemy with SQLite as the default database, ensuring the ORM models are defined in the `models/` directory. Implement basic CORS support to allow requests from any origin during development. The `main.py` should initialize the Flask app, database, and register blueprints for routes. Ensure a `requirements.txt` is generated with all necessary dependencies (Flask, Flask-SQLAlchemy, Flask-Migrate, Flask-CORS).
```

### Prompt 1.2: Implement User Management Module

**Context:** The application requires user authentication and role-based access. Users will have roles such as 'Admin', 'Broker Partner', 'Internal Manager', and 'Client'. Each user will be associated with a company.

**Task:**

```
Qoder, within the 'synergy-backend' project, create a `user.py` model in `src/models/` for user management. The `User` model should include fields for `id` (primary key), `username` (unique), `email` (unique), `password_hash`, `role` (string, e.g., 'Admin', 'Broker Partner', 'Internal Manager', 'Client'), and `company_id` (foreign key to a `Company` model). Implement methods for password hashing and verification. Create a corresponding blueprint in `src/routes/user.py` with API endpoints for user registration, login (placeholder for JWT), and fetching user profiles. Ensure the routes are protected (placeholder for authentication middleware). Update `main.py` to register this blueprint.
```

### Prompt 1.3: Implement Company Management Module

**Context:** The application needs to manage information about various companies, including buyers, sellers, and broker partners. Companies will have a due diligence status.

**Task:**

```
Qoder, create a `company.py` model in `src/models/` for company management. The `Company` model should include fields for `id` (primary key), `name` (unique), `address`, `contact_person`, `contact_email`, `phone_number`, `type` (e.g., 'Buyer', 'Seller', 'Broker Partner'), and `due_diligence_status` (string, e.g., 'Pending', 'Approved', 'Rejected'). Create a corresponding blueprint in `src/routes/company.py` with API endpoints for creating, retrieving, updating, and deleting company records. Update `main.py` to register this blueprint.
```

### Prompt 1.4: Implement Deal Management Module

**Context:** The core of the application is deal management, tracking the lifecycle of oil and gas deals. Deals will involve a buyer, a seller, and a broker, and will have various stages and associated documents.

**Task:**

```
Qoder, create a `deal.py` model in `src/models/` for deal management. The `Deal` model should include fields for `id` (primary key), `title`, `description`, `buyer_id` (foreign key to `Company`), `seller_id` (foreign key to `Company`), `broker_id` (foreign key to `User`), `status` (string, e.g., 'Prospect', 'Negotiation', 'CPA Approved', 'Closed'), `value`, `currency`, `start_date`, `end_date`, and `documents` (JSONB field for storing document links/metadata). Create a corresponding blueprint in `src/routes/deal.py` with API endpoints for creating, retrieving, updating, and deleting deal records. Include an endpoint to fetch deal statistics (e.g., total active deals, deals by status). Update `main.py` to register this blueprint.
```

### Prompt 1.5: Implement Lead Management Module

**Context:** The application needs to manage leads coming from various sources, including subscription services like Global Buyers Online. Leads need to be qualified and assigned.

**Task:**

```
Qoder, create a `lead.py` model in `src/models/` for lead management. The `Lead` model should include fields for `id` (primary key), `source` (e.g., 'Global Buyers Online', 'Website'), `contact_name`, `contact_email`, `contact_phone`, `company_name`, `status` (string, e.g., 'New', 'Qualified', 'Contacted', 'Converted'), `assigned_to_user_id` (foreign key to `User`), and `notes`. Create a corresponding blueprint in `src/routes/lead.py` with API endpoints for creating (including a webhook endpoint for automated capture), retrieving, updating, and deleting lead records. Include an endpoint to fetch lead statistics (e.g., new leads, converted leads). Update `main.py` to register this blueprint.
```

### Prompt 1.6: Implement Platts Pricing Module

**Context:** The application requires real-time Platts benchmark prices for various fuels. Initially, this will be mock data, but the system should be designed for easy integration with a real data feed.

**Task:**

```
Qoder, create a `platts_price.py` model in `src/models/` for Platts pricing. The `PlattsPrice` model should include fields for `id` (primary key), `product_type` (e.g., 'Brent', 'WTI', 'Jet A1'), `price`, `unit` (e.g., 'barrel', 'MT', 'MMBtu'), `currency`, `source`, and `date` (timestamp). Create a corresponding blueprint in `src/routes/platts.py` with API endpoints for retrieving current prices and historical data. Implement a `/api/prices/seed` endpoint (POST request) to populate the database with mock data for 7 major oil/gas products over 30 days, as demonstrated in the previous session. Update `main.py` to register this blueprint.
```

### Prompt 1.7: Integrate Calendar Booking API (Nylas/Cronofy)

**Context:** The application needs to allow broker partners to schedule meetings directly within the app. This requires integration with a third-party calendar service.

**Task:**

```
Qoder, integrate a calendar booking API (prefer Nylas or Cronofy) into the 'synergy-backend' project. Create a new service module in `src/services/calendar_service.py` to handle all interactions with the external API. Implement OAuth 2.0 for user calendar connection (Google Calendar, Outlook). Develop backend endpoints in `src/routes/calendar.py` for: 
1. Connecting user calendars.
2. Fetching user availability.
3. Creating new calendar events.
4. Handling webhooks from the calendar API for event updates. 
Extend the `User` model to store calendar-related tokens securely. Create a `Meeting` model in `src/models/meeting.py` to store scheduled meeting details. Update `main.py` to register the new blueprint.
```

### Prompt 1.8: Integrate AI Assistant API (OpenAI/Azure OpenAI)

**Context:** The application needs an AI Assistant to help close deals and act as an "AI Teammate" on calls. This requires integration with a conversational AI service.

**Task:**

```
Qoder, integrate the OpenAI Assistants API (or Azure OpenAI Assistants API) into the 'synergy-backend' project. Create a new service module in `src/services/ai_assistant_service.py` to manage interactions with the AI API. Implement backend endpoints in `src/routes/ai_assistant.py` for: 
1. Creating and managing AI Assistants (defining instructions, tools).
2. Managing conversational threads (sending user messages, receiving AI responses).
3. Maintaining conversation context. 
Extend existing models or create a `Conversation` model in `src/models/conversation.py` to store interaction history. Ensure secure handling of API keys. Update `main.py` to register the new blueprint.
```

### Prompt 1.9: Integrate E-Signature API (BoldSign/DocuSign)

**Context:** The application needs a DocuSign-like functionality for contracts, allowing broker partners to generate, send, and manage contracts for electronic signatures.

**Task:**

```
Qoder, integrate an e-signature API (prefer BoldSign or DocuSign) into the 'synergy-backend' project. Create a new service module in `src/services/esignature_service.py` to handle all interactions with the external API. Implement backend endpoints in `src/routes/esignature.py` for: 
1. Generating contract documents from templates with deal-specific data.
2. Creating and sending signature requests to multiple recipients.
3. Tracking the status of signature requests.
4. Retrieving completed and signed documents. 
5. Handling webhooks from the e-signature API for status updates. 
Create `Contract` and `DocumentTemplate` models in `src/models/` to manage contracts and templates. Update `main.py` to register the new blueprint.
```

### Prompt 1.10: Integrate Automated Messaging APIs (Twilio for SMS, SendGrid for Email)

**Context:** The application needs to send automated text messages and emails for notifications, reminders, and communications, and also process incoming webhooks.

**Task:**

```
Qoder, integrate Twilio for SMS and SendGrid for email into the 'synergy-backend' project. Create service modules in `src/services/sms_service.py` and `src/services/email_service.py` respectively. Implement backend endpoints in `src/routes/messaging.py` for: 
1. Sending automated SMS messages using Twilio.
2. Sending automated email messages using SendGrid.
3. A generic webhook endpoint to receive and process incoming webhooks from various services (e.g., lead sources). 
Create a `NotificationLog` model in `src/models/notification_log.py` to log all sent messages. Ensure secure handling of API keys and compliance with messaging regulations. Update `main.py` to register the new blueprint.
```

---

## Phase 2: Synergy Supply Chain App Frontend Development Prompts

**Objective:** Develop a responsive React frontend for the Synergy Supply Chain App, consuming data from the Flask backend and providing a user-friendly interface for all functionalities.

### Prompt 2.1: Initialize React Frontend and Core Layout

**Context:** Starting a new React project that will consume the Flask backend API. The UI should be modern, responsive, and built with Tailwind CSS and shadcn/ui components.

**Task:**

```
Qoder, initialize a new React frontend project named 'synergy-frontend' using Vite. Configure it with Tailwind CSS and integrate shadcn/ui components. Set up a basic responsive layout with a navigation bar (Dashboard, Deals, Leads, Platts Pricing, Companies, Login) and a main content area. Configure API proxy in `vite.config.js` to point to the Flask backend (e.g., `/api` to `http://localhost:5001/api`). The `App.jsx` should define the main application structure and routing. Ensure all necessary dependencies (React, React Router, Tailwind CSS, shadcn/ui) are included.
```

### Prompt 2.2: Develop Dashboard Module

**Context:** The dashboard is the main landing page, providing an overview of key metrics and recent activity.

**Task:**

```
Qoder, develop the Dashboard module for the 'synergy-frontend' project. Create a `Dashboard.jsx` component that fetches and displays key metrics from the backend (e.g., active deals, new leads, pending due diligence, total revenue) using the `/api/deals/stats` and `/api/leads/stats` endpoints. Include a 


recent activity feed. Ensure the dashboard components are responsive and visually appealing, utilizing shadcn/ui components for cards, charts (e.g., Recharts for simple data visualization), and lists. Implement basic routing to navigate to other sections of the app.
```

### Prompt 2.3: Develop Deal Management Module (Frontend)

**Context:** The Deals section allows broker partners to view, create, update, and manage oil and gas deals.

**Task:**

```
Qoder, develop the Deal Management module for the 'synergy-frontend' project. Create a `Deals.jsx` component that interacts with the backend `/api/deals` endpoints. Implement:
1. A table view to display all deals, with filtering, sorting, and pagination capabilities.
2. A form for creating new deals, allowing users to input deal details, select buyer/seller companies, and assign a broker.
3. A detailed view for individual deals, showing all deal information, status, and associated documents (placeholder for document display).
4. Functionality to update and delete deals. 
Utilize shadcn/ui components for tables, forms, and dialogs. Ensure the UI is responsive and provides a clear overview of deal progress.
```

### Prompt 2.4: Develop Lead Management Module (Frontend)

**Context:** The Leads section allows broker partners to view, create, update, and manage incoming leads.

**Task:**

```
Qoder, develop the Lead Management module for the 'synergy-frontend' project. Create a `Leads.jsx` component that interacts with the backend `/api/leads` endpoints. Implement:
1. A table view to display all leads, with filtering, sorting, and pagination capabilities.
2. A form for manually creating new leads, including source, contact information, and company details.
3. A detailed view for individual leads, showing all lead information and allowing status updates (e.g., 'New' to 'Qualified').
4. Functionality to update and delete leads. 
Utilize shadcn/ui components for tables, forms, and dialogs. Ensure the UI supports lead qualification and assignment workflows.
```

### Prompt 2.5: Develop Company Management Module (Frontend)

**Context:** The Companies section allows users to view, create, update, and manage company profiles (buyers, sellers, broker partners).

**Task:**

```
Qoder, develop the Company Management module for the 'synergy-frontend' project. Create a `Companies.jsx` component that interacts with the backend `/api/companies` endpoints. Implement:
1. A table view to display all companies, with filtering, sorting, and pagination capabilities.
2. A form for creating new company profiles, including name, address, contact details, type, and due diligence status.
3. A detailed view for individual companies, showing all company information and associated users/deals.
4. Functionality to update and delete company records. 
Utilize shadcn/ui components for tables, forms, and dialogs. Ensure the UI supports managing different company types and their due diligence status.
```

### Prompt 2.6: Develop Platts Pricing Module (Frontend)

**Context:** The Platts Pricing section displays real-time (or mock) benchmark prices for various oil and gas products.

**Task:**

```
Qoder, develop the Platts Pricing module for the 'synergy-frontend' project. Create a `PlattsPricing.jsx` component that interacts with the backend `/api/prices/current` and `/api/prices/history` endpoints. Implement:
1. A display of current prices for key oil and gas products (Brent, WTI, Jet A1, EN590, D6, LNG, LPG).
2. A chart (using Recharts) to visualize historical price trends for selected products.
3. A mechanism to refresh pricing data. 
Utilize shadcn/ui components for displaying data and Recharts for data visualization. Ensure the UI is clear and easy to understand for market data.
```

### Prompt 2.7: Develop Calendar Booking UI (Frontend)

**Context:** The frontend needs to provide a user interface for broker partners to manage their calendar and schedule meetings using the integrated calendar API.

**Task:**

```
Qoder, develop the Calendar Booking UI for the 'synergy-frontend' project. Create a `CalendarBooking.jsx` component that interacts with the backend `/api/calendar` endpoints. Implement:
1. A calendar view (e.g., using a React calendar library) to display the broker partner's availability.
2. A form to create new meeting events, allowing selection of date, time, duration, participants, and linking to a deal.
3. UI elements for connecting external calendars (e.g., Google Calendar, Outlook Calendar) via OAuth.
4. Display of scheduled meetings and their status. 
Utilize shadcn/ui components for forms and dialogs, and integrate a suitable React calendar library. Ensure the UI is intuitive for scheduling and managing appointments.
```

### Prompt 2.8: Develop AI Assistant UI (Frontend)

**Context:** The frontend needs a user interface for interacting with the AI Assistant, potentially as a chat interface or an 


AI Teammate during calls.

**Task:**

```
Qoder, develop the AI Assistant UI for the 'synergy-frontend' project. Create an `AIAssistant.jsx` component that interacts with the backend `/api/ai_assistant` endpoints. Implement:
1. A chat-like interface for users to interact with the AI Assistant.
2. Display of AI Assistant responses, potentially with suggestions or actions.
3. Functionality to send user messages to the AI Assistant.
4. (Optional, if feasible) Integration points for real-time call transcription and AI response display during virtual meetings. 
Utilize shadcn/ui components for the chat interface. Ensure the UI is responsive and provides a clear, contextual interaction with the AI.
```

### Prompt 2.9: Develop E-Signature UI (Frontend)

**Context:** The frontend needs a user interface for broker partners to generate, send, and manage contracts for electronic signatures.

**Task:**

```
Qoder, develop the E-Signature UI for the 'synergy-frontend' project. Create an `ESignature.jsx` component that interacts with the backend `/api/esignature` endpoints. Implement:
1. A dashboard to view all contracts, their status (e.g., 'Draft', 'Sent', 'Signed', 'Declined'), and associated deals.
2. A form to generate new contracts from templates, allowing users to select a template, populate deal data, and specify recipients.
3. A mechanism to send contracts for signature, redirecting users to the e-signature provider's platform for the signing ceremony.
4. Functionality to view and download signed contracts. 
Utilize shadcn/ui components for tables, forms, and status indicators. Ensure the UI provides a clear workflow for contract management.
```

### Prompt 2.10: Develop Automated Messaging UI (Frontend)

**Context:** The frontend needs a user interface for configuring and managing automated SMS and email notifications.

**Task:**

```
Qoder, develop the Automated Messaging UI for the 'synergy-frontend' project. Create a `Messaging.jsx` component that interacts with the backend `/api/messaging` endpoints. Implement:
1. A section for users to configure their notification preferences (e.g., opt-in/out of SMS, email types).
2. A view to display a log of sent SMS and email messages.
3. (Optional) A UI for creating and managing message templates. 
Utilize shadcn/ui components for forms, toggles, and tables. Ensure the UI is intuitive for managing communication preferences and reviewing message history.
```

---

## Phase 3: Synergy Supply Chain Website Development Prompts

**Objective:** Develop a professional marketing website for the Synergy Supply Chain App, showcasing its features, benefits, and providing access to the app and relevant information. The website should be responsive and optimized for SEO.

### Prompt 3.1: Initialize Marketing Website Project

**Context:** Create a new static website project that will serve as the marketing and informational hub for the Synergy Supply Chain App. The website should be modern, responsive, and easy to maintain.

**Task:**

```
Qoder, initialize a new static website project named 'synergy-website' using a modern static site generator (e.g., Next.js, Astro, or a simple HTML/CSS/JS setup if preferred for simplicity). Implement a responsive design with a clear navigation structure. The website should include a homepage, features page, pricing page, about us page, and a contact page. Use Tailwind CSS for styling. Ensure the project structure is clean and ready for content population.
```

### Prompt 3.2: Develop Homepage Content and Layout

**Context:** The homepage should be engaging and clearly communicate the value proposition of the Synergy Supply Chain App.

**Task:**

```
Qoder, develop the homepage for the 'synergy-website' project. Design a compelling layout that includes:
1. A prominent hero section with a clear headline, sub-headline, and a call-to-action button to 'Get Started' (linking to the app).
2. Sections highlighting key features of the Synergy App (e.g., Deal Management, Platts Pricing, AI Assistant, E-Signature).
3. Testimonials or success stories.
4. A section for partner integrations (Global Buyers Online, World Energy Consultants).
5. A footer with navigation links and copyright information. 
Ensure the design is visually appealing, responsive, and uses modern web design principles. Include placeholder text and images.
```

### Prompt 3.3: Develop Features Page

**Context:** A dedicated page to detail all the functionalities of the Synergy Supply Chain App.

**Task:**

```
Qoder, develop the 'Features' page for the 'synergy-website' project. Create a page that provides in-depth descriptions of all major features of the Synergy App, including:
1. Dashboard & Analytics
2. Deal Management
3. Lead Management
4. Company Management
5. Platts Pricing Integration
6. Calendar Booking
7. AI Assistant
8. E-Signature
9. Automated Messaging 
For each feature, include a brief description, key benefits, and relevant screenshots or icons (placeholders). Organize the content logically for easy readability.
```

### Prompt 3.4: Develop Pricing Page

**Context:** A page to outline the pricing structure for the Synergy Supply Chain App.

**Task:**

```
Qoder, develop the 'Pricing' page for the 'synergy-website' project. Design a clear and concise pricing page that outlines different subscription tiers (e.g., Basic, Pro, Enterprise) with their respective features and pricing. Include a comparison table if applicable. Ensure clear calls-to-action for each tier.
```

### Prompt 3.5: Develop About Us and Contact Pages

**Context:** Essential pages for providing company information and contact details.

**Task:**

```
Qoder, develop the 'About Us' and 'Contact' pages for the 'synergy-website' project. The 'About Us' page should include information about the company's mission, vision, and team. The 'Contact' page should provide a contact form (placeholder for backend integration), email address, and phone number. Ensure both pages are professionally designed and easy to navigate.
```

---

## Phase 4: Real-time Data Connection Prompts

**Objective:** Implement real-time data updates between the backend, frontend, and potentially mobile applications to ensure instant synchronization of information.

### Prompt 4.1: Implement WebSocket for Real-time Deal Updates

**Context:** Deal status, lead updates, and other critical information need to be reflected instantly across all connected clients (web and mobile).

**Task:**

```
Qoder, implement WebSocket functionality in the 'synergy-backend' Flask project using Flask-SocketIO. Create a WebSocket endpoint (e.g., `/ws`) that broadcasts real-time updates for deal status changes, new leads, and other relevant events to all connected frontend and mobile clients. Modify the backend services (e.g., Deal, Lead services) to emit WebSocket events whenever a relevant data change occurs. On the 'synergy-frontend' React project, integrate a WebSocket client to listen for these real-time updates and dynamically update the Dashboard, Deals, and Leads components without requiring a page refresh.
```

### Prompt 4.2: Real-time Platts Pricing Updates

**Context:** Platts pricing data should be updated frequently and reflected in real-time on the frontend.

**Task:**

```
Qoder, enhance the Platts Pricing module in the 'synergy-backend' to fetch and update pricing data from an external source (placeholder for actual API integration) at regular intervals (e.g., every 15 minutes). Implement a mechanism to push these updated prices to connected frontend clients via the existing WebSocket connection. On the 'synergy-frontend' React project, ensure the Platts Pricing component automatically updates when new data is received via WebSocket.
```

---

## Phase 5: iOS & Android App Generation and Download Prompts

**Objective:** Generate native iOS and Android applications from the existing React frontend, making them downloadable from the marketing website.

### Prompt 5.1: Configure React Native Project for iOS and Android

**Context:** Convert the existing React frontend into a cross-platform mobile application using React Native. The app should maintain the same UI/UX and consume the same backend API.

**Task:**

```
Qoder, convert the 'synergy-frontend' React project into a React Native project named 'synergy-mobile-app'. Configure it for both iOS and Android platforms. Ensure that the existing React components and logic are adapted for React Native, consuming the same Flask backend API. Set up the necessary build configurations for both platforms. The mobile app should mirror the functionality of the web app, including Dashboard, Deals, Leads, Companies, Platts Pricing, Calendar Booking, AI Assistant, E-Signature, and Automated Messaging features.
```

### Prompt 5.2: Generate iOS Application Build

**Context:** Create a production-ready build of the iOS application.

**Task:**

```
Qoder, generate a production-ready iOS build (.ipa file) for the 'synergy-mobile-app' project. Ensure all necessary signing certificates and provisioning profiles are handled (placeholder for actual credentials). The build should be optimized for performance and size. Provide the output .ipa file.
```

### Prompt 5.3: Generate Android Application Build

**Context:** Create a production-ready build of the Android application.

**Task:**

```
Qoder, generate a production-ready Android build (.apk or .aab file) for the 'synergy-mobile-app' project. Ensure all necessary signing keys are handled (placeholder for actual credentials). The build should be optimized for performance and size. Provide the output .apk or .aab file.
```

### Prompt 5.4: Integrate App Downloads on Marketing Website

**Context:** The marketing website needs to provide direct download links for the generated iOS and Android applications.

**Task:**

```
Qoder, modify the 'synergy-website' project to include a dedicated 'Download App' section or page. Provide clear download buttons for the iOS app (linking to the .ipa file or App Store link) and the Android app (linking to the .apk/.aab file or Google Play Store link). Ensure the download links are prominent and easily accessible from the homepage.
```

---

## Phase 6: Publishing Instructions Prompts

**Objective:** Provide detailed, step-by-step instructions for publishing the web application on GoDaddy and the mobile applications on Apple App Store and Google Play Store.

### Prompt 6.1: Instructions for Publishing Website on GoDaddy

**Context:** The 'synergy-website' needs to be published and hosted on GoDaddy.

**Task:**

```
Qoder, generate detailed, step-by-step instructions for publishing the 'synergy-website' on GoDaddy. The instructions should cover:
1. Domain registration and DNS configuration (pointing to the hosting server).
2. Choosing a suitable hosting plan (e.g., shared hosting, VPS).
3. Uploading website files (e.g., via FTP or GoDaddy's file manager).
4. Configuring SSL/TLS certificates.
5. Setting up email accounts (if applicable).
6. Best practices for website maintenance and updates on GoDaddy.
Assume the user has a GoDaddy account and a registered domain.
```

### Prompt 6.2: Instructions for Publishing iOS App on Apple App Store

**Context:** The generated iOS application needs to be published on the Apple App Store.

**Task:**

```
Qoder, generate detailed, step-by-step instructions for publishing the 'synergy-mobile-app' (iOS version) on the Apple App Store. The instructions should cover:
1. Creating an Apple Developer account.
2. Registering app IDs and provisioning profiles.
3. Generating necessary certificates.
4. Using Xcode to archive and upload the app build (.ipa file) to App Store Connect.
5. Configuring app metadata (name, description, screenshots, keywords).
6. Setting up pricing and availability.
7. Submitting the app for review.
8. Responding to review feedback.
Assume the user has an Apple Developer account and access to Xcode.
```

### Prompt 6.3: Instructions for Publishing Android App on Google Play Store

**Context:** The generated Android application needs to be published on the Google Play Store.

**Task:**

```
Qoder, generate detailed, step-by-step instructions for publishing the 'synergy-mobile-app' (Android version) on the Google Play Store. The instructions should cover:
1. Creating a Google Play Developer account.
2. Preparing the app for release (signing the app, optimizing).
3. Creating a new application in the Google Play Console.
4. Uploading the app bundle (.aab file) or APK.
5. Configuring app listing details (name, description, screenshots, categories).
6. Setting up pricing and distribution.
7. Managing releases and rollouts.
8. Monitoring app performance and user reviews.
Assume the user has a Google Play Developer account.
```

---

## Conclusion

These prompts provide a comprehensive set of instructions for the Qoder Agentic Coding Platform to build the entire Synergy Supply Chain ecosystem. By leveraging Qoder's agentic capabilities, spec-driven development, and tool integration, these prompts aim to automate the development process from backend to frontend, web to mobile, and even provide guidance for deployment and publishing. The atomic nature of these prompts ensures clarity and allows for iterative development and refinement within the Qoder environment. The integration of real-time data updates and external APIs will create a dynamic and powerful application suite for oil and gas deal management.

