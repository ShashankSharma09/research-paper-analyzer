# Research Analyzer — Project Implementation Roadmap & Todo List

This document outlines the step-by-step, atomic, and sequentially ordered project todo list to build the **Research Analyzer** platform. 

To prevent dependency conflicts or overlapping work, the tasks are ordered such that **each task must be completed before the next task begins**. Every task specifies its inputs, implementation steps, and concrete verification criteria.

---

## Phase 1: Local Development Infrastructure Setup

### Task 1: Repository & Directory Structure Initialization
- **Objective:** Create the Git repository and standard folder structure for the monorepo containing the backend service, frontend application, and shared assets.
- **Implementation Steps:**
  1. Initialize a Git repository in the project root.
  2. Create the following directories:
     - `/backend` (for FastAPI and Python ML modules)
     - `/frontend` (for Next.js application)
     - `/infrastructure` (for Docker Compose and local environments)
     - `/shared` (for mock documents and seed data templates)
  3. Create a root `.gitignore` file configured for both Python (virtualenv, `__pycache__`, `.pytest_cache`) and Node.js (`node_modules`, `.next`, `.env.local`).
- **Inputs:** None.
- **Outputs / Verification:** A clean Git repository with the structured folders and `.gitignore` pushed to the main branch.

---

### Task 2: Configure Docker Compose for Local Services
- **Objective:** Set up PostgreSQL, Qdrant (vector database), and Redis (Celery broker) as containerized services for local development.
- **Implementation Steps:**
  1. Create `/infrastructure/docker-compose.yml`.
  2. Configure a PostgreSQL service with dynamic user credentials, a standard database named `research_analyzer`, and exposed port `5432`. Include the `pgvector` extension setup in the database initialization if possible.
  3. Configure a Qdrant service with storage volume mapping and exposed ports `6333` (REST API) and `6334` (gRPC API).
  4. Configure a Redis service with storage persistence and exposed port `6379`.
- **Inputs:** Completion of Task 1.
- **Outputs / Verification:** Run `docker compose up -d` in the `/infrastructure` directory and verify that all three services are running and accessible on their respective ports.

---

### Task 3: Backend FastAPI Project Setup
- **Objective:** Initialize the Python development environment, install packages, and set up a basic FastAPI server.
- **Implementation Steps:**
  1. In `/backend`, initialize a virtual environment (`python -m venv venv`) and activate it.
  2. Create a `/backend/requirements.txt` containing: `fastapi`, `uvicorn`, `sqlalchemy`, `alembic`, `pydantic`, `psycopg2-binary`, `qdrant-client`, `redis`, `celery`, `python-dotenv`, `pydantic-settings`.
  3. Initialize a basic FastAPI entry point in `/backend/app/main.py` containing a root route returning `{"status": "healthy"}`.
  4. Create an `.env.example` in `/backend` specifying database connection strings, Qdrant URLs, and Redis endpoints.
- **Inputs:** Completion of Task 2.
- **Outputs / Verification:** Install dependencies via `pip install -r requirements.txt`. Run the server using `uvicorn app.main:app --reload` and verify that accessing `http://127.0.0.1:8000/` returns the healthy JSON status.

---

### Task 4: Frontend Next.js Project Initialization
- **Objective:** Initialize the Next.js frontend with Tailwind CSS, shadcn/ui components, and baseline page structure.
- **Implementation Steps:**
  1. In the project root, run `npx create-next-app@latest frontend --typescript --tailwind --app --src-dir --import-alias "@/*"` with non-interactive flags where possible.
  2. Navigate to `/frontend` and run `npx shadcn-ui@latest init` to configure the UI theme. Choose the CSS-variable based theme matching the "Jenni AI" clean light/dark style specified in the design document.
  3. Install styling/icon dependencies: `npm install lucide-react framer-motion clsx tailwind-merge`.
  4. Edit `/frontend/src/app/page.tsx` to display a basic layout structure.
- **Inputs:** Completion of Task 3.
- **Outputs / Verification:** Run `npm run dev` in `/frontend` and verify that the page displays successfully at `http://localhost:3000/`.

---

## Phase 2: Database Schema & Vector Store Setup

### Task 5: Setup PostgreSQL Database Models & Alembic Migrations
- **Objective:** Define the SQLAlchemy ORM schema for proposals, compliance validation results, AI scoring reports, and audit logs.
- **Implementation Steps:**
  1. In `/backend/app/db/models.py`, define the SQL tables:
     - `users`: id, email, hashed_password, role (e.g., administrator, evaluator, domain_expert, funding_authority).
     - `proposals`: id, tracking_id, title, status (e.g., pending, processing, completed, failed), raw_text_path, file_url, created_at, updated_at.
     - `proposal_metadata`: proposal_id, parsed_metadata (JSON containing author, institution, budget, etc.).
     - `compliance_results`: proposal_id, status (compliant/violated), risk_score, violations (JSON).
     - `evaluation_scores`: proposal_id, total_score, parameter_scores (JSON containing technical, innovation, impact, etc.), confidence_score.
     - `audit_logs`: id, user_id, action, timestamp, metadata (JSON).
  2. Initialize Alembic in `/backend` via `alembic init alembic`. Configure `alembic.ini` to connect to PostgreSQL.
- **Inputs:** Completion of Task 4.
- **Outputs / Verification:** Run `alembic revision --autogenerate -m "initial_schema"` and apply the migrations via `alembic upgrade head`. Check PostgreSQL to verify all tables are successfully created.

---

### Task 6: Establish Qdrant Vector Collection Initialization
- **Objective:** Write a utility script to define and initialize the vector collection for proposal embeddings.
- **Implementation Steps:**
  1. In `/backend/app/core/vector_store.py`, import the `qdrant_client`.
  2. Create a connection client targeting the local Qdrant container.
  3. Write an initialization function that checks if a collection named `proposals_collection` exists. If not, create it.
  4. Configure the collection with `vector_size = 1024` (matching BAAI/bge-large-en-v1.5 embeddings size) and `distance = Cosine`.
- **Inputs:** Completion of Task 5.
- **Outputs / Verification:** Execute a test script running the initialization function and query the Qdrant API (`http://localhost:6333/collections`) to confirm `proposals_collection` is active.

---

## Phase 3: Proposal Extraction & Processing Pipeline (Celery Workers)

### Task 7: Integrate PyMuPDF & Docling for Document Parsing
- **Objective:** Create a Python service to parse and extract structured text, metadata, and tables from PDF and DOCX files.
- **Implementation Steps:**
  1. Install parsing dependencies in `/backend`: `pymupdf`, `docx2txt`, `docling`.
  2. In `/backend/app/services/parser.py`, create a parsing function `parse_document(file_path: str) -> dict`.
  3. Implement PyMuPDF logic to extract raw text and basic metadata (author, title, page count) from PDFs.
  4. Implement `Docling` or `Camelot` processing logic to extract tables (especially budget sheets) as structured JSON elements.
- **Inputs:** Completion of Task 6.
- **Outputs / Verification:** Write a unit test script that feeds a mock research proposal PDF into `parse_document()` and asserts that raw text is successfully extracted and any budget table is structured into a valid JSON array.

---

### Task 8: Integrate PaddleOCR for Scanned Document Handling
- **Objective:** Add OCR capability using PaddleOCR to handle scanned PDFs or images where text cannot be parsed directly.
- **Implementation Steps:**
  1. Install OCR dependencies in `/backend/requirements.txt`: `paddleocr`, `paddlepaddle`. (Note: Configure fallback for CPUs).
  2. In `/backend/app/services/ocr.py`, write a function `perform_ocr(file_path: str) -> str`.
  3. Implement layout-aware OCR extraction: read page images, detect text blocks, perform text extraction, and combine them chronologically.
  4. Update `parser.py` to check if the extracted text length from Task 7 is near-zero; if so, trigger `perform_ocr()`.
- **Inputs:** Completion of Task 7.
- **Outputs / Verification:** Feed a scanned PDF page image into `perform_ocr()` and verify that the output text matches the image text with >97% accuracy.

---

### Task 9: Initialize Celery Worker & Redis Task Queue
- **Objective:** Configure Celery to handle long-running document processing tasks in the background.
- **Implementation Steps:**
  1. Define a Celery app instance in `/backend/app/core/celery_app.py` pointed to Redis as broker and backend.
  2. Create `/backend/app/tasks/proposal_tasks.py` containing an asynchronous task wrapper `process_proposal_task(proposal_id: int)`.
  3. Inside the task, write the pipeline sequence:
     - Update proposal status in the DB to `processing`.
     - Execute document parser/OCR.
     - Save parsed text path and extracted metadata to the DB.
     - Update status to `completed` (placeholder for next pipeline steps).
- **Inputs:** Completion of Task 8.
- **Outputs / Verification:** Start a Celery worker in the backend folder using `celery -A app.core.celery_app worker --loglevel=info`. Trigger a test task from a python shell and confirm the worker processes it and updates the database record.

---

## Phase 4: Data Seeding & Historical Ingestion

### Task 10: Setup AI Embedding Service (BGE-Large)
- **Objective:** Implement a local service to generate 1024-dimensional semantic embeddings using the `BAAI/bge-large-en-v1.5` model.
- **Implementation Steps:**
  1. Add dependencies to `/backend/requirements.txt`: `sentence-transformers`, `torch`.
  2. Create `/backend/app/services/embeddings.py`. Write a class `EmbeddingService` that loads `BAAI/bge-large-en-v1.5` onto the CPU/GPU via Hugging Face.
  3. Write a method `generate_embeddings(text: str) -> list[float]` that splits text into chunks, generates vector embeddings, and aggregates/averages them to represent the entire proposal context.
- **Inputs:** Completion of Task 9.
- **Outputs / Verification:** Run a script that inputs a sentence to the service and asserts that the output is a list of floats of exactly length 1024.

---

### Task 11: Write NSF Dataset Parsing & Ingestion Script
- **Objective:** Build a pipeline script to parse the `nsf_cleaned_dataset.csv` file and batch index historical proposals.
- **Implementation Steps:**
  1. Create `/backend/app/scripts/ingest_nsf.py`. Use `pandas` to read the large `nsf_cleaned_dataset.csv` chunk-by-chunk.
  2. For each proposal in the dataset, extract crucial metadata fields: abstract, title, primary investigator, funding amount, and institution.
  3. Save the proposal metadata as historical records in PostgreSQL.
- **Inputs:** Completion of Task 10, availability of `nsf_cleaned_dataset.csv` in `/Research Docs`.
- **Outputs / Verification:** Run the script for a small batch (e.g., first 100 rows) and query the PostgreSQL database to verify the rows exist in the database.

---

### Task 12: Generate & Store Historical Embeddings in Qdrant
- **Objective:** Compute semantic embeddings for the seeded NSF historical dataset and save them in Qdrant.
- **Implementation Steps:**
  1. Update `/backend/app/scripts/ingest_nsf.py` to generate embeddings for each proposal's abstract/text using the `EmbeddingService`.
  2. Store the generated vectors in Qdrant's `proposals_collection` with payloads containing proposal IDs, titles, and domains.
  3. Implement batch processing (e.g., batch size of 50-100 vectors) to prevent memory issues during embedding calculation.
- **Inputs:** Completion of Task 11.
- **Outputs / Verification:** Run the script to ingest a subset of the NSF data. Confirm via Qdrant's REST API that the number of stored points matches the processed batch count.

---

## Phase 5: Semantic Intelligence & ML Engines

### Task 13: Build Semantic Similarity & Novelty Engine
- **Objective:** Implement the vector search query service to identify duplicates and evaluate the semantic novelty score of new proposals.
- **Implementation Steps:**
  1. Create `/backend/app/services/similarity.py`.
  2. Write a function `check_proposal_similarity(new_proposal_vector: list[float], limit: int = 5) -> dict`.
  3. Use Qdrant to perform a Cosine similarity search using `new_proposal_vector`.
  4. Formulate the novelty assessment logic:
     - If similarity score > 0.90: flag as "High Duplicate Risk".
     - Novelty Score = `(1.0 - max_similarity_score) * 100`.
- **Inputs:** Completion of Task 12.
- **Outputs / Verification:** Query `check_proposal_similarity` with a test embedding and assert that it returns the top matching historical proposal IDs, similarity percentages, and a correctly calculated novelty score.

---

### Task 14: Implement Domain Classifier Service (ModernBERT)
- **Objective:** Implement a classification model to tag proposals automatically with research domains (e.g., Mining, Safety, AI).
- **Implementation Steps:**
  1. Install dependencies: `transformers`, `scikit-learn`.
  2. In `/backend/app/services/classifier.py`, load the classifier model (e.g., zero-shot classifier or fine-tuned ModernBERT).
  3. Write a function `classify_proposal(text: str) -> dict` that returns confidence scores for each of the six target domains:
     - Mining Technology
     - Safety & Sustainability
     - AI & Automation
     - Environmental Research
     - Energy Optimization
     - Resource Management
- **Inputs:** Completion of Task 13.
- **Outputs / Verification:** Test the classification function with a sample text rich in mining terms and verify that "Mining Technology" or "Resource Management" receives the highest confidence score.

---

### Task 15: Implement Topic Modeling & Keyword Extraction
- **Objective:** Extract technical keywords and primary research topics from the parsed text of a proposal.
- **Implementation Steps:**
  1. Add `spacy` or `nltk` to dependencies for keyword filtering.
  2. In `/backend/app/services/topics.py`, implement an extraction pipeline:
     - Tokenize text and filter out stop words and common academic phrases.
     - Use TF-IDF or KeyBERT approach to extract the top 10 relevant keywords.
     - Group keywords into thematic clusters representing proposal sub-topics.
- **Inputs:** Completion of Task 14.
- **Outputs / Verification:** Pass a text sample through the service and assert that the output contains a list of exactly the top 10 keywords and extracted topics.

---

### Task 16: Automated Proposal Scoring Engine
- **Objective:** Implement a scoring algorithm that evaluates proposals against weighted criteria.
- **Implementation Steps:**
  1. Create `/backend/app/services/scoring.py`.
  2. Define weighted parameters (Innovation level 25%, Methodology 20%, Technical feasibility 15%, Research impact 15%, Scalability 10%, Budget appropriateness 15%).
  3. Write a scoring logic function:
     - Extract section scores from parsed structural sections (e.g., matching keywords of methodology against standard guidelines).
     - Calculate overall score based on the weights.
     - Return the score breakdown, confidence score, and evaluation reasons.
- **Inputs:** Completion of Task 15.
- **Outputs / Verification:** Test the scoring service with mock parsed data and verify that the final weighted score is calculated accurately out of 100.

---

### Task 17: AI Recommendations & Explainable Summary Generation
- **Objective:** Build a pipeline using LangChain to generate natural language explanations and summaries of the evaluation results.
- **Implementation Steps:**
  1. Create `/backend/app/services/recommendations.py`.
  2. Configure LangChain with an LLM connector (supporting a local model or configured endpoint).
  3. Construct prompt templates that intake the parsed text, similarity metrics, classification labels, and compliance checks.
  4. Write functions to generate:
     - A concise executive evaluation summary.
     - Explanation of the novelty score and flagged similarity risks.
     - Reviewer assignment suggestions based on the classified domains.
- **Inputs:** Completion of Task 16.
- **Outputs / Verification:** Run the service on a mock evaluated proposal and verify that the generated summary is a coherent paragraph outlining the evaluation highlights and risks.

---

## Phase 6: Financial Compliance & Rules Engine

### Task 18: Build Budget & Cost parsing Service
- **Objective:** Develop a utility to isolate and parse numerical budget details from proposal spreadsheets or text tables.
- **Implementation Steps:**
  1. In `/backend/app/services/finance.py`, create a parsing method `parse_financial_data(parsed_tables: list) -> dict`.
  2. Extract expense categories: Equipment costs, Personnel salaries, Consumables, Overhead, Travel.
  3. Structure the data into a standardized budget map containing itemized expenses and totals.
- **Inputs:** Completion of Task 17.
- **Outputs / Verification:** Provide a list of parsed table rows from a PDF and confirm that it outputs a clean, structured financial map showing total costs and category breakdowns.

---

### Task 19: Build Budget Compliance Rules Engine
- **Objective:** Implement programmatic rules to check if the budget adheres to funding cap-limits and constraints.
- **Implementation Steps:**
  1. Write a function `validate_compliance(budget_map: dict, guidelines: dict) -> dict` in `/backend/app/services/finance.py`.
  2. Implement checks for:
     - Total funding request exceeding cap limits.
     - Individual categories (e.g., Travel costs exceeding 10% of total budget).
     - Anomaly detection (e.g., zero allocation for research materials).
     - Missing document attachments required for budget validation.
- **Inputs:** Completion of Task 18.
- **Outputs / Verification:** Run the rules engine with a budget map containing excessive travel costs and confirm that the engine returns a warning flag for travel expenses.

---

### Task 20: Financial Risk & Recommendation Output
- **Objective:** Synthesize compliance violations into a clean financial risk score and generate action recommendations.
- **Implementation Steps:**
  1. Create a function `generate_financial_report(violations: list) -> dict` in `/backend/app/services/finance.py`.
  2. Calculate a financial risk score (0-100) based on severity flags (high/medium/low).
  3. Generate human-readable guidance on how to fix compliance errors (e.g., "Reduce equipment allocation by ₹5,00,000 to meet guideline thresholds").
- **Inputs:** Completion of Task 19.
- **Outputs / Verification:** Input a list of 1 high-severity and 1 low-severity violation, and verify that it outputs a high risk score and two logical remediation text guidelines.

---

## Phase 7: Backend API Integration & RBAC

### Task 21: Implement Authentication & Role-Based Access Control (RBAC)
- **Objective:** Set up JWT authentication and role-based validation middleware in the FastAPI application.
- **Implementation Steps:**
  1. Create `/backend/app/core/security.py` containing password hashing (bcrypt) and JWT generation/decoding functions.
  2. In `/backend/app/api/deps.py`, create a dependency injection middleware `get_current_active_user`.
  3. Create role-check dependencies (e.g., `check_role("domain_expert")`) that block requests if the authenticated user's database role doesn't match.
- **Inputs:** Completion of Task 20.
- **Outputs / Verification:** Write API unit tests targeting an endpoint protected with RBAC. Confirm a 401 response for anonymous requests, 403 for unauthorized roles, and 200 for correct roles.

---

### Task 22: Core Proposals Upload & Status API Endpoints
- **Objective:** Build endpoints for file upload and status polling.
- **Implementation Steps:**
  1. Create `/backend/app/api/endpoints/proposals.py`.
  2. Implement `POST /proposals/upload` that:
     - Receives PDF/DOCX file inputs.
     - Saves the file locally (or uploads to storage).
     - Creates a pending record in PostgreSQL.
     - Enqueues the Celery processing task.
     - Returns a `tracking_id` and the database `proposal_id`.
  3. Implement `GET /proposals/{id}/status` that returns the processing status.
- **Inputs:** Completion of Task 21.
- **Outputs / Verification:** Run a CURL request uploading a file, receive a tracking ID, and poll the status endpoint until the state changes to `completed`.

---

### Task 23: Build Complete Evaluation Results Fetch API
- **Objective:** Create an API endpoint to retrieve complete evaluated details for a proposal.
- **Implementation Steps:**
  1. Create endpoint `GET /proposals/{id}/evaluation` in `/backend/app/api/endpoints/proposals.py`.
  2. Construct a DB query returning proposal metadata, classification tags, similarity scores, budget compliance validations, and AI-generated scoring and recommendations.
  3. Format the data into a unified JSON schema matching the expectations of the frontend dashboard.
- **Inputs:** Completion of Task 22.
- **Outputs / Verification:** Call the endpoint for a completed proposal and check that the returned payload contains keys for `similarity`, `classification`, `scoring`, `compliance`, and `recommendation`.

---

### Task 24: Audit Logs & Administrative Endpoints
- **Objective:** Create endpoints for system auditing, proposal list indexing, and administration.
- **Implementation Steps:**
  1. Implement `GET /proposals` with filtering (status, domain, date range) and pagination.
  2. Implement an API endpoint `GET /admin/audit-logs` that allows administrators to query logged security and review events.
  3. Ensure every analysis read/write action records an entry in the `audit_logs` SQL table.
- **Inputs:** Completion of Task 23.
- **Outputs / Verification:** Make a review action and fetch `/admin/audit-logs` to confirm that the action is recorded correctly with timestamp and user email.

---

## Phase 8: Frontend Foundation & Shared Components

### Task 25: Implement Global Design System & CSS Variables
- **Objective:** Configure Tailwind CSS variables to support brand themes, typography, cards, and transitions according to the UI/UX guide.
- **Implementation Steps:**
  1. Edit `/frontend/src/app/globals.css` to define HSL values for themes (colors matching Brand Colors: Primary `#5B7CFA`, neutral background `#F7F9FC`, secondary text `#6B7280`).
  2. Configure dark mode variables with deep colors like `#0B1020` and `#121826`.
  3. Adjust `tailwind.config.js` to include styling rules for custom border radiuses (buttons `14px`, cards `20px`), custom shadow maps, and animations (progressive reveals, pulsing glows).
- **Inputs:** Completion of Task 24.
- **Outputs / Verification:** Serve the frontend and inspect the stylesheet to confirm custom variables match the styling document.

---

### Task 26: Build Common Navigation Sidebar & Layout Shell
- **Objective:** Implement the primary dashboard dashboard wrapper with the responsive navigation sidebar.
- **Implementation Steps:**
  1. Create `/frontend/src/components/layout/Sidebar.tsx`. Include navigation tabs: Overview, Proposal Queue, Similarity, Classification, Financial, AI Recommendations, Analytics, Settings.
  2. Create `/frontend/src/components/layout/Header.tsx` featuring search bar, notification center, and profile settings.
  3. Assemble these components in the base template `/frontend/src/app/layout.tsx` to wrap page routes.
- **Inputs:** Completion of Task 25.
- **Outputs / Verification:** Load the dashboard UI and confirm that the sidebar renders correctly on both desktop and tablet screens.

---

### Task 27: Implement Frontend Global State Manager (Zustand)
- **Objective:** Create a global store to manage authenticated user state, global search, and proposal queues.
- **Implementation Steps:**
  1. Install Zustand: `npm install zustand`.
  2. Create `/frontend/src/store/useAppStore.ts`.
  3. Define state actions:
     - Authenticated user data and active role details.
     - Shared query parameters (filters, search queries).
     - Active proposal loading queues.
- **Inputs:** Completion of Task 26.
- **Outputs / Verification:** Verify that components can read/write parameters dynamically through standard store queries in react code.

---

### Task 28: Base Card & Status Badge Components
- **Objective:** Create shared UI elements including premium card containers and soft pill badges.
- **Implementation Steps:**
  1. Create `/frontend/src/components/ui/PremiumCard.tsx` with rounded corners (20px), subtle shadow, soft border, hover elevation animation.
  2. Create `/frontend/src/components/ui/StatusBadge.tsx` that styles status texts (e.g., Compliant = Soft green, Risk/Alert = Soft red, Pending = Soft amber) using Tailwind classes.
- **Inputs:** Completion of Task 27.
- **Outputs / Verification:** Render a list of test proposals utilizing both cards and badges, ensuring correct color and style rendering.

---

## Phase 9: Frontend Views & Interactive Elements

### Task 29: Landing & Authentication Forms Page
- **Objective:** Build the main application landing page with the login portal component.
- **Implementation Steps:**
  1. Develop a landing section in `/frontend/src/app/page.tsx` incorporating clean typography, soft background gradients, and value statements.
  2. Create a `/frontend/src/app/login/page.tsx` that renders user forms.
  3. Connect the form inputs to make authenticating requests to backend login APIs, setting JWT tokens in secure cookie cookies on success.
- **Inputs:** Completion of Task 28.
- **Outputs / Verification:** Input invalid credentials and assert error output. Input valid credentials and confirm it redirects the user to `/dashboard`.

---

### Task 30: Dashboard Home & Proposal Intake Component
- **Objective:** Implement the drag-and-drop file upload interface on the main dashboard view.
- **Implementation Steps:**
  1. Create `/frontend/src/app/dashboard/page.tsx`.
  2. Build a file upload widget `/frontend/src/components/dashboard/FileUploader.tsx`. Use standard drag-and-drop event listeners.
  3. Hook the file submit actions to make multi-part form requests to `POST /proposals/upload`.
  4. Display live feedback states (Uploading, Processing, Complete) using smooth CSS transitions.
- **Inputs:** Completion of Task 29.
- **Outputs / Verification:** Upload a test PDF proposal. Confirm the interface displays progress loaders and then updates the main page queue.

---

### Task 31: Proposal Queue Table Interface
- **Objective:** Build a data table displaying the queue of submitted proposals.
- **Implementation Steps:**
  1. Install table libraries: `npm install @tanstack/react-table`.
  2. Create `/frontend/src/components/dashboard/ProposalTable.tsx`.
  3. Display rows containing tracking IDs, titles, status badges, submit date, and action triggers.
  4. Add interactive search filtering, status filtering, and paginations.
- **Inputs:** Completion of Task 30.
- **Outputs / Verification:** Input a search query in the search bar and confirm that list rows dynamically filter list items instantly.

---

### Task 32: Detailed Review Workspace: Similarity & Classification Pages
- **Objective:** Create the analysis pages for semantic similarity metrics and domain classifications.
- **Implementation Steps:**
  1. Create `/frontend/src/app/dashboard/proposals/[id]/page.tsx` to handle review analytics routing.
  2. Create a component `/frontend/src/components/details/SimilarityAnalysis.tsx` showing:
     - Radial progress indicator representing the novelty score.
     - Top similar proposal cards showing matched text snippets side-by-side.
  3. Create a component `/frontend/src/components/details/ClassificationAnalysis.tsx` showing:
     - Domain classification weights using horizontal progress bars.
     - Word clouds or tags showing primary proposal keywords.
- **Inputs:** Completion of Task 31.
- **Outputs / Verification:** View a completed proposal's details. Confirm that similarity scores match database entries and word clouds render list tokens correctly.

---

### Task 33: Detailed Review Workspace: Financial & Evaluation Report Pages
- **Objective:** Implement detail views showing financial compliance audits and overall score cards.
- **Implementation Steps:**
  1. Create `/frontend/src/components/details/FinancialCompliance.tsx` showing:
     - A breakdown of budget allocations using Recharts (pie/bar chart).
     - Color-coded violation banners listing guideline compliance status.
  2. Create `/frontend/src/components/details/EvaluationScoring.tsx` showing:
     - Radial gauges showing total and criteria scores (Innovation, Feasibility, etc.).
     - An AI recommendation panel displaying explainable summaries.
- **Inputs:** Completion of Task 32.
- **Outputs / Verification:** Verify that financial charts load data accurately and compliance banners highlight specific budget limit violations properly.

---

### Task 34: Global Analytics Dashboard View
- **Objective:** Develop the system-wide executive dashboard displaying aggregated insights.
- **Implementation Steps:**
  1. Create `/frontend/src/app/dashboard/analytics/page.tsx`.
  2. Using Recharts, create visualizations:
     - Approval ratio trend line charts.
     - Domain distribution bar charts.
     - Budget allocation scatter/pie charts.
     - Average evaluation timelines.
- **Inputs:** Completion of Task 33.
- **Outputs / Verification:** Open the analytics view and verify that charts load correctly, update with filters, and are responsive to display sizes.

---

### Task 35: Admin Portal: Audit Logs & User Roles Management
- **Objective:** Create the administrative panel interface for system control.
- **Implementation Steps:**
  1. Create `/frontend/src/app/dashboard/admin/page.tsx` (restricting access via middleware checks for user role).
  2. Build a paginated table displaying system audit logs fetched from `/admin/audit-logs`.
  3. Add a user management editor permitting administrators to update user roles.
- **Inputs:** Completion of Task 34.
- **Outputs / Verification:** Log in as an administrator, view the logs table, search for a specific user action, and ensure log entries match.

---

## Phase 10: System Integration, Performance Optimization & Verification

### Task 36: Integrate Next.js Frontend with FastAPI Backend APIs
- **Objective:** Configure frontend proxy services, base API clients, and verify client-server integration.
- **Implementation Steps:**
  1. Create a base API fetch client configuration in `/frontend/src/lib/api.ts` with error handlings and automated header injections for authentication tokens.
  2. Set up environment config mappings `.env.local` linking frontend network calls to the backend API host.
- **Inputs:** Completion of Task 35.
- **Outputs / Verification:** Confirm that frontend page actions successfully send queries and receive payloads from the API without encountering CORS issues.

---

### Task 37: Implement Framer Motion Animations & Micro-Interactions
- **Objective:** Add UI animations and interactive visual polish to the front-end application.
- **Implementation Steps:**
  1. Implement subtle hover animations (lifting cards, glowing borders) across dashboard items.
  2. Implement progressive entrance layouts for dashboard sections using Framer Motion `<motion.div>` tags.
  3. Add a pulse glow effect on active AI processing statuses in the proposal queue.
- **Inputs:** Completion of Task 36.
- **Outputs / Verification:** Interact with dashboard items and verify that animations perform smoothly within the 150ms-300ms window without performance stuttering.

---

### Task 38: End-to-End Integration Testing & Validation
- **Objective:** Build test cases validating the full workflow from initial proposal upload to complete AI evaluation.
- **Implementation Steps:**
  1. Create a Python integration test suite `/backend/tests/integration_flow.py` using `pytest`.
  2. The test should:
     - Upload a sample PDF proposal.
     - Poll the Celery worker task until completion status.
     - Assert that PostgreSQL records are created for metadata, scores, and compliance.
     - Assert that embeddings exist in the Qdrant index.
- **Inputs:** Completion of Task 37.
- **Outputs / Verification:** Run `pytest integration_flow.py` and confirm that all test stages pass successfully.

---

### Task 39: Performance Benchmarking & Memory Optimization
- **Objective:** Verify that system performance fulfills the 2-5 minute processing requirement for complex proposal evaluations.
- **Implementation Steps:**
  1. Build a benchmarking script that uploads 5 large PDF proposals concurrently.
  2. Monitor CPU, memory, and database connection metrics.
  3. Optimize embedding chunk sizes or model cache allocations if processing exceeds the time bounds.
- **Inputs:** Completion of Task 38.
- **Outputs / Verification:** Run the benchmark and verify that all 5 large documents complete parsing, similarity evaluation, and scoring in under 5 minutes total.

---

### Task 40: Accessibility (WCAG 2.1) Auditing & Fixes
- **Objective:** Verify that the frontend complies with accessibility guidelines.
- **Implementation Steps:**
  1. Execute accessibility audits (e.g., using lighthouse or automated linting).
  2. Review elements to ensure:
     - Clear focus rings for keyboard navigation.
     - ARIA label tags on interactive controls and dashboard graphs.
     - Acceptable text-to-background contrast ratios.
- **Inputs:** Completion of Task 39.
- **Outputs / Verification:** Verify that the lighthouse accessibility evaluation reports a score of >95.

---

### Task 41: Multi-Role Flow Verification
- **Objective:** Manually verify that user dashboards dynamically adapt based on RBAC roles (Evaluator, Domain Expert, Admin).
- **Implementation Steps:**
  1. Log in with an **Evaluator** profile; confirm access to queues and upload options, but no admin access.
  2. Log in with a **Domain Expert** profile; confirm access to technical score inputs and reviews, but blocked from editing overall configurations.
  3. Log in with an **Administrator** profile; confirm access to audit logs and system controls.
- **Inputs:** Completion of Task 40.
- **Outputs / Verification:** Verify that access restriction alerts (e.g., 403 Forbidden screens) render correctly for blocked dashboard paths.

---

### Task 42: Final Packaging & Production Build Generation
- **Objective:** Generate production-ready container builds for the application backend and frontend.
- **Implementation Steps:**
  1. Create `/backend/Dockerfile` and optimize image sizes using multi-stage builds.
  2. Create `/frontend/Dockerfile` targeting a Next.js production build setup.
  3. Create production Docker Compose configurations linking the containerized app backend, workers, and Next.js frontend build.
- **Inputs:** Completion of Task 41.
- **Outputs / Verification:** Run the production compose suite locally, verify all services start, and check that the web frontend loads on port `80` correctly.
