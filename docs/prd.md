**Product Requirements Document (PRD)**

**AI-Powered Intelligent Evaluation System for R&D Proposal Screening and Analysis**

**1. Project Overview**

**1.1 Introduction**

The proposed platform is an AI-powered intelligent evaluation system designed to automate and enhance the screening, analysis, scoring, and recommendation process for R&D proposals submitted to NaCCER/CMPDI.

The system aims to reduce manual effort, improve consistency in proposal evaluation, accelerate decision-making, and ensure transparent, explainable, and guideline-compliant assessments.

The platform will leverage:

- Natural Language Processing (NLP)

- Semantic Similarity Models

- Explainable AI (XAI)

- Rule-Based Financial Validation

- Machine Learning Classification Models

- Intelligent Recommendation Systems

**2. Objectives**

**2.1 Primary Goals**

- Automate proposal screening and evaluation workflows.

- Detect duplicate or low-novelty proposals using semantic analysis.

- Standardize technical and financial scoring.

- Improve transparency in evaluation decisions.

- Reduce proposal review turnaround time.

- Enable explainable AI-driven recommendations.

- Support domain experts with intelligent insights and risk indicators.

**2.2 Business Goals**

- Increase efficiency of NaCCER/CMPDI review operations.

- Reduce human bias in evaluation.

- Improve funding allocation quality.

- Enable centralized proposal intelligence and analytics.

- Create an auditable and policy-compliant evaluation ecosystem.

**3. Stakeholders & Target Users**

**3.1 Primary Users**

| **User Type**                            | **Responsibilities**                        |
|------------------------------------------|---------------------------------------------|
| NaCCER Research Evaluation Team          | Initial screening, proposal management      |
| CMPDI/CIL Domain Experts                 | Technical assessment and validation         |
| Ministry of Coal (MoC) Review Committees | Strategic review and approval               |
| R&D Funding Authorities                  | Funding decisions and compliance monitoring |

**3.2 Secondary Stakeholders**

- Research Institutions

- Internal Auditors

- Policy Makers

- Compliance Officers

- System Administrators

**4. Problem Statement**

Current R&D proposal evaluation processes are:

- Manual and time-consuming

- Prone to inconsistent scoring

- Difficult to scale

- Vulnerable to duplicate submissions

- Lacking explainability and centralized intelligence

The absence of automated semantic analysis and financial compliance verification creates inefficiencies and delays in funding decisions.

**5. Proposed Solution**

Develop a centralized AI-powered platform capable of:

- Parsing and understanding proposal documents

- Measuring novelty and duplication risks

- Scoring proposals automatically

- Validating financial structures

- Classifying proposals into research domains

- Generating explainable recommendations and summaries

- Assisting evaluators through intelligent dashboards

**6. Functional Requirements**

**6.1 Proposal Submission & Intake**

**Features**

- Upload proposals in PDF/DOCX formats

- Metadata extraction

- OCR support for scanned documents

- Version management

- Proposal tracking ID generation

**Inputs**

- Proposal document

- Budget sheets

- Supporting annexures

**Outputs**

- Parsed proposal data

- Structured proposal representation

**6.2 Semantic Novelty Detection**

**Objective**

Identify proposal similarity, duplication, and novelty level.

**Capabilities**

- Semantic embedding generation

- Similarity comparison with historical proposals

- Research gap identification

- Novelty scoring

**AI Techniques**

- Transformer-based NLP models

- Sentence embeddings

- Vector similarity search

**Outputs**

- Similarity percentage

- Top matching historical proposals

- Novelty score

- Duplicate risk alerts

**6.3 Automated Proposal Scoring**

**Evaluation Categories**

- Technical feasibility

- Innovation level

- Research impact

- Methodology quality

- Scalability

- Sustainability

- Budget appropriateness

- Timeline realism

**Features**

- Weighted scoring engine

- Rule-based + ML hybrid evaluation

- Dynamic scoring templates

**Outputs**

- Overall score

- Parameter-wise score breakdown

- Confidence score

**6.4 Financial Compliance Validation**

**Objective**

Ensure budget alignment with approved funding guidelines.

**Features**

- Budget anomaly detection

- Cap-limit verification

- Expense category validation

- Missing document checks

- Cost distribution analysis

**Outputs**

- Compliance status

- Violation flags

- Financial risk score

- Recommendation summary

**6.5 AI-Powered Proposal Classification**

**Objective**

Automatically categorize proposals.

**Classification Categories**

- Mining Technology

- Safety & Sustainability

- AI & Automation

- Environmental Research

- Energy Optimization

- Resource Management

**Features**

- Multi-label classification

- Keyword extraction

- Topic modeling

**Outputs**

- Domain category

- Research tags

- Suggested reviewer mapping

**6.6 Explainable Review Dashboard**

**Core Components**

- Proposal overview

- Similarity visualization

- Score breakdown charts

- Financial risk indicators

- AI-generated evaluation summary

- Recommendation engine

- Reviewer comments

**Dashboard Features**

- Interactive filters

- Search & analytics

- Comparative proposal analysis

- Export reports

- Audit logs

**7. Non-Functional Requirements**

| **Category**   | **Requirement**                         |
|----------------|-----------------------------------------|
| Performance    | Process proposal within 2--5 minutes    |
| Scalability    | Support thousands of proposals annually |
| Availability   | 99.5% uptime                            |
| Security       | End-to-end encryption                   |
| Reliability    | Fault-tolerant architecture             |
| Explainability | Transparent AI recommendations          |
| Compliance     | Government data handling standards      |

**8. System Architecture**

**8.1 High-Level Architecture**

**Frontend Layer**

- Web dashboard

- Admin portal

- Reviewer interface

**Backend Layer**

- API Gateway

- Authentication Service

- Proposal Processing Engine

- AI Evaluation Engine

- Notification Service

**AI/ML Layer**

- NLP Processing Pipeline

- Embedding Generation Service

- Similarity Engine

- Classification Models

- Scoring Models

**Data Layer**

- Relational Database

- Vector Database

- Document Storage

- Audit Logs

**9. AI/ML Modules**

**9.1 NLP Parsing Engine**

**Functions**

- Document parsing

- Named entity extraction

- Section segmentation

- Metadata extraction

**9.2 Semantic Similarity Engine**

**Functions**

- Embedding creation

- Vector comparison

- Duplicate detection

**Technologies**

- BERT/Sentence Transformers

- FAISS/Pinecone/Weaviate

**9.3 Scoring Intelligence Module**

**Functions**

- Feature extraction

- Weighted evaluation

- Predictive scoring

**9.4 Recommendation Engine**

**Functions**

- Funding recommendation

- Reviewer assignment

- Risk estimation

**9.5 Explainability Engine**

**Functions**

- Justification generation

- Explainable score factors

- AI transparency summaries

**10. User Workflows**

**10.1 Proposal Evaluation Workflow**

1.  Proposal uploaded

2.  System parses document

3.  AI generates embeddings

4.  Similarity analysis performed

5.  Proposal classified

6.  Financial validation executed

7.  Automated scoring generated

8.  Dashboard displays insights

9.  Domain expert reviews recommendations

10. Final decision recorded

**11. User Stories**

**As a Research Evaluator**

I want proposals to be automatically screened so that I can reduce manual effort.

**As a Domain Expert**

I want AI-generated insights and novelty analysis so that I can make informed decisions faster.

**As a Funding Authority**

I want compliance and financial validation so that funding risks are minimized.

**As an Administrator**

I want audit logs and tracking so that the system remains transparent and accountable.

**12. Dashboard Requirements**

**12.1 Reviewer Dashboard**

**Widgets**

- Proposal queue

- Pending reviews

- Similarity alerts

- High-risk proposals

- Funding recommendations

**12.2 Analytics Dashboard**

**Visualizations**

- Proposal trends

- Approval ratios

- Domain distribution

- Budget analytics

- Evaluation timelines

**12.3 Executive Dashboard**

**KPIs**

- Funding efficiency

- Proposal quality index

- Innovation score trends

- Duplicate submission statistics

**13. Security & Compliance**

**Security Features**

- Role-based access control (RBAC)

- Multi-factor authentication

- Encrypted document storage

- API security

- Audit trails

**Compliance Requirements**

- Government data security standards

- Secure archival policies

- Proposal confidentiality enforcement

**14. Data Requirements**

**Data Sources**

- Historical R&D proposals

- Funding guidelines

- Evaluation criteria documents

- Reviewer feedback datasets

**Data Storage**

- Structured relational storage

- Unstructured document storage

- Vector embeddings database

**15. Technology Stack (Suggested)**

| **Layer**  | **Suggested Technologies**  |
|------------|-----------------------------|
| Frontend   | Next.js / React             |
| Backend    | FastAPI / Node.js           |
| Database   | PostgreSQL                  |
| Vector DB  | Pinecone / Weaviate         |
| AI Models  | Sentence Transformers, BERT |
| OCR        | Tesseract / PaddleOCR       |
| Deployment | Docker + Kubernetes         |
| Cloud      | Azure / AWS / NIC Cloud     |

**16. Evaluation Metrics**

**AI Performance Metrics**

| **Metric**                     | **Target** |
|--------------------------------|------------|
| Classification Accuracy        | \>90%      |
| Similarity Detection Precision | \>92%      |
| False Positive Duplicate Rate  | \<5%       |
| Scoring Consistency            | \>95%      |
| OCR Accuracy                   | \>97%      |

**17. Success Metrics**

**Operational KPIs**

- 60--70% reduction in manual review time

- Faster funding decisions

- Increased proposal processing capacity

- Improved evaluation consistency

**User Adoption KPIs**

- Reviewer satisfaction score

- System usage frequency

- Dashboard engagement rate

**18. Future Enhancements**

**Phase 2 Features**

- Generative AI review assistant

- Voice-based proposal summaries

- Automated reviewer assignment optimization

- Predictive funding success analytics

- Multi-language proposal support

**Phase 3 Features**

- Integration with national R&D databases

- Cross-institution collaboration intelligence

- AI-powered policy recommendation engine

**19. Risks & Challenges**

| **Risk**              | **Mitigation**                 |
|-----------------------|--------------------------------|
| Poor OCR quality      | Hybrid OCR + manual correction |
| Biased scoring models | Human-in-loop review           |
| Data privacy concerns | Encryption + RBAC              |
| Model drift           | Periodic retraining            |
| Low explainability    | XAI-based transparency layer   |

**20. Conclusion**

The AI-Powered Intelligent Evaluation System aims to modernize the R&D proposal evaluation lifecycle within NaCCER/CMPDI by introducing automation, explainability, and intelligent decision support.

The platform will significantly improve:

- Evaluation speed

- Transparency

- Consistency

- Funding efficiency

- Research quality assessment

By combining AI-driven semantic intelligence with explainable analytics and compliance validation, the system can become a strategic digital infrastructure for future R&D governance and funding management.
