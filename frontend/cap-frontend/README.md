# Enterprise AI & Decision Intelligence Platform (EADIP)

> Transforming Data, Knowledge, Models, and Agents into Governed Business Decisions.

An open-source, enterprise-oriented AI platform combining Generative AI,
Predictive Analytics, Decision Intelligence, Agentic AI, Governance,
Risk Management, Continuous Auditing, and Intelligent Automation.

---

## 1. Overview

The Enterprise AI & Decision Intelligence Platform (EADIP) is a modular
AI platform designed to transform enterprise data, organizational
knowledge, predictive models, and intelligent agents into actionable
business insights.

The platform aims to bridge the gap between traditional Data Science,
Generative AI, and enterprise decision-making.

Rather than building isolated AI applications, EADIP explores how
multiple AI capabilities can operate within a unified architecture.

The project follows an incremental development approach, introducing
capabilities through independently defined Minimum Viable Products (MVPs).

### Core Capabilities

- Conversational Artificial Intelligence
- Natural Language Database Querying
- Business Intelligence and Data Visualization
- Enterprise Knowledge Retrieval
- Retrieval-Augmented Generation (RAG)
- Predictive and Prescriptive Analytics
- Machine Learning Model Integration
- Multi-Agent Orchestration
- Autonomous Agent Workflows
- AI Governance and Risk Management
- Continuous Auditing
- AI Evaluation and Observability
- Synthetic Data Generation
- AI Security and Red Team Testing
- Cost Intelligence and FinOps
- Enterprise Integrations through MCP
- Knowledge Graph Intelligence

---

## 2. Product Vision

### Vision 2030

Build an integrated Enterprise AI & Decision Intelligence Platform
capable of supporting the complete lifecycle of intelligent
enterprise decision-making.

The platform is designed to progressively evolve from conversational
AI into a governed ecosystem of specialized and autonomous agents.

### Mission

Enable organizations to transform enterprise information into
explainable, traceable, secure, and actionable business decisions.

### Strategic Objectives

1. Democratize access to enterprise information.
2. Enable natural language interaction with corporate data.
3. Integrate predictive models into intelligent workflows.
4. Support business decisions through analytical insights.
5. Automate knowledge retrieval and information analysis.
6. Introduce specialized and autonomous AI agents.
7. Improve governance, risk management, and auditability.
8. Enable continuous evaluation of AI systems.
9. Optimize AI infrastructure and operational costs.
10. Support enterprise integration and interoperability.

---

## 3. Technology Stack

### Frontend

- Angular
- TypeScript
- CSS

### Backend

- Python
- FastAPI
- Pydantic
- REST APIs

### AI Infrastructure

- Ollama
- Llama 3.2
- Local Large Language Models

### Data & Analytics (Planned)

- PostgreSQL
- SQLAlchemy
- pgvector
- Pandas
- Scikit-learn
- XGBoost
- SHAP

### Agentic AI (Planned)

- Multi-Agent Orchestration
- Autonomous Agent Workflows
- Tool Calling
- Model Context Protocol (MCP)

### Infrastructure

- Docker
- Docker Compose
- GitHub
- VS Code

### Observability & Evaluation (Planned)

- OpenTelemetry
- AI Evaluation Framework
- Automated Testing
- Operational Metrics

Technology selections may evolve through documented
Architectural Decision Records (ADRs).

---

## 4. System Architecture

### Current Architecture

The current implementation provides a functional conversational
AI application powered by a locally hosted language model.

```text
User
 |
 v
Angular Frontend
 |
 v
FastAPI Backend
 |
 v
Conversation Agent
 |
 +-- Session Management
 |
 +-- Conversation Memory
 |
 +-- Prompt Management
 |
 v
Ollama Service
 |
 v
Llama 3.2
 |
 v
Generated Response
```

### Target Architecture

The long-term architecture introduces specialized intelligence
layers connected through governed agent orchestration.

```text
Enterprise Users
       |
       v
Conversational Interface
       |
       v
Identity & Access Management
       |
       v
FastAPI Services
       |
       v
Agent Orchestration Layer
       |
       +------------------------------+
       |              |               |
       v              v               v
Data & Analytics   Knowledge      Predictive
Intelligence       Intelligence   Intelligence
       |              |               |
       v              v               v
SQL Databases      RAG Engine     ML Models
       |              |               |
       +--------------+---------------+
                      |
                      v
             Decision Intelligence
                      |
                      v
              Business Insights
                      |
                      v
              Human Oversight
```

### Cross-Cutting Capabilities

The following capabilities are designed to evolve
throughout the platform:

- Security and Identity
- Governance
- Risk Management
- Auditability
- Observability
- AI Evaluation
- Cost Management
- Responsible AI
- Human-in-the-Loop Controls

---

## 5. Current Development Status

### MVP 0 - Foundation

**Status: Completed**

Implemented capabilities:

- Angular frontend
- FastAPI backend
- Ollama integration
- Llama 3.2 integration
- Docker environment
- Docker Compose
- End-to-end conversational flow
- Basic chat interface
- Loading indicator
- Keyboard interaction
- VS Code development tasks
- Initial architecture documentation
- Architectural Decision Records

### MVP 1 - Conversational Agent

**Status: Completed**

Implemented capabilities:

- Conversation history
- Conversation Agent layer
- Session Management
- Session Memory
- Session Isolation
- Prompt Management
- Memory Provider
- New Conversation
- Scrollable Chat Interface
- Automatic Scrolling
- Basic Application Logging

### Next Milestone

**MVP 2 - Decision Intelligence Agent**

Enable secure natural language interaction with
structured enterprise data.

---

# 6. Official Product Roadmap

The roadmap defines the planned evolution of EADIP.

Completed MVPs represent implemented capabilities.

Future MVPs describe planned functionality
and may be refined as the architecture evolves.

---

## MVP 0 - Foundation

**Status: Completed**

### Objective

Establish the technical foundation of the platform.

### Deliverables

- Angular Frontend
- FastAPI Backend
- Ollama Integration
- Llama 3.2 Integration
- Docker Environment
- End-to-End Chat
- Initial Architecture
- Project Documentation

---

## MVP 1 - Conversational Agent

**Status: Completed**

### Objective

Transform isolated AI interactions into
context-aware conversations.

### Deliverables

- Conversation History
- Conversation Agent Architecture
- Session Management
- Session Memory
- Session Isolation
- Prompt Management
- Memory Provider
- Application Logging
- New Conversation

---

## MVP 2 - Decision Intelligence Agent

**Status: Planned**

### Objective

Enable natural language interaction with enterprise databases.

### Deliverables

- Natural Language to SQL
- Data Dictionary
- Semantic Layer
- Query Validation
- Read-Only Query Execution
- KPI Discovery
- Business Metrics Engine
- Explainable SQL
- Analytical Summaries
- Business Decision Insights

### Example Questions

- Which department had the highest turnover?
- How many employees joined this year?
- Compare revenue across business units.
- What was the percentage change in operational costs?

### Security Considerations

- Read-only database credentials
- Query validation
- Restricted database objects
- Query execution limits
- Sensitive data protection

---

## MVP 3 - Analytics Visualization & Executive Insights

**Status: Planned**

### Objective

Transform analytical results into interactive
business visualizations and executive insights.

### Deliverables

- Dynamic Charts
- KPI Visualization
- Analytical Tables
- Executive Dashboards
- AI-Generated Visualizations
- Business Performance Summaries
- Data Storytelling
- Executive Narratives
- Evidence-Based Recommendations

### Example

```text
Business Question
       |
       v
Database Analysis
       |
       v
KPI Calculation
       |
       v
Dynamic Visualization
       |
       v
Executive Summary
```

---

## MVP 4 - Enterprise Knowledge Intelligence

**Status: Planned**

### Objective

Enable conversational interaction with enterprise
knowledge through Retrieval-Augmented Generation.

### Supported Knowledge Sources

- PDF Documents
- Word Documents
- PowerPoint Presentations
- Corporate Policies
- Internal Procedures
- FAQs
- Regulatory Documents
- Operational Manuals
- Knowledge Repositories

### Deliverables

- Document Ingestion
- Document Processing
- Text Chunking
- Embedding Generation
- Vector Search
- Retrieval Pipeline
- Source Citations
- Knowledge Assistant
- Document Version Awareness

### Example Questions

- What is the privileged access policy?
- What is the employee termination procedure?
- Which policy governs customer data retention?
- What are the requirements for a specific internal control?

---

## MVP 5 - Predictive Intelligence & Decision Support

**Status: Planned**

### Objective

Integrate traditional Machine Learning models
into conversational decision-support workflows.

### Deliverables

- Machine Learning Model Integration
- Model Registry
- Prediction Services
- Scikit-learn Integration
- XGBoost Integration
- Random Forest Models
- CatBoost Integration
- SHAP Explanations
- Explainable AI
- Predictive Analytics
- Business Interpretation
- Decision Support Recommendations

### Example

```text
Business Question
       |
       v
Predictive Model
       |
       v
Prediction
       |
       v
Model Explanation
       |
       v
Business Interpretation
       |
       v
Decision Support
```

Recommendations must distinguish model predictions,
observed evidence, and assumptions.

---

## MVP 6 - Multi-Agent Knowledge & Analytics Fusion

**Status: Planned**

### Objective

Combine analytical intelligence, enterprise knowledge,
and specialized agents into coordinated workflows.

### Deliverables

- Coordinator Agent
- Database Agent
- Analytics Agent
- Knowledge Agent
- RAG Agent
- Visualization Agent
- Governance Agent
- Risk Agent
- Agent Selection Interface
- Automatic Agent Routing
- Unified Business Responses

### Knowledge & Analytics Fusion

```text
User Question
       |
       v
Coordinator Agent
       |
       +------------------+
       |                  |
       v                  v
Database Agent       Knowledge Agent
       |                  |
       v                  v
SQL Results          RAG Evidence
       |                  |
       +------------------+
                  |
                  v
       Unified Decision Context
                  |
                  v
          Business Response
```

---

## MVP 7 - Autonomous & Prescriptive Agents

**Status: Planned**

### Objective

Enable controlled autonomous workflows
and prescriptive decision-support capabilities.

### Deliverables

- Agent Planning
- Goal Decomposition
- Tool Selection
- Agent Delegation
- Workflow Orchestration
- Task Execution
- Prescriptive Analytics
- Scenario Simulation
- Human Approval Gates
- Execution Boundaries

### Operation Modes

- Manual Agent Selection
- Coordinated Multi-Agent Execution
- Controlled Autonomous Execution

### Example

```text
Analyze operational performance
       |
       v
Identify anomalies
       |
       v
Investigate possible causes
       |
       v
Generate visualizations
       |
       v
Recommend actions
       |
       v
Human Review
```

---

## MVP 8 - Security & Identity

**Status: Planned**

### Objective

Introduce enterprise authentication,
authorization, and access controls.

### Deliverables

- JWT Authentication
- Role-Based Access Control
- User Management
- Session Security
- Permission Management
- Data Access Policies
- Least-Privilege Access
- Secure Configuration Management

---

## MVP 9 - Observability & AI Evaluation Platform

**Status: Planned**

### Objective

Monitor system behavior and continuously
evaluate the quality of AI responses.

### Observability

- Agent Tracing
- Prompt Tracing
- Workflow Monitoring
- Model Latency
- Token Usage
- Error Monitoring
- Operational Metrics

### AI Evaluation Framework

- Golden Datasets
- Regression Testing
- Prompt Evaluation
- Agent Evaluation
- Hallucination Detection
- Retrieval Evaluation
- Response Quality Assessment
- Benchmarking

### Expected Outcome

Establish measurable quality criteria
for AI-assisted workflows.

---

## MVP 10 - Governance, Risk & Compliance

**Status: Planned**

### Objective

Introduce enterprise AI governance
and risk-aware operational controls.

### Governance

- AI Governance Policies
- Model Governance
- Prompt Governance
- Model Lifecycle Controls
- Decision Traceability

### Risk Management

- AI Risk Assessment
- Model Risk
- Operational Risk
- Compliance Risk
- Risk Classification
- Control Monitoring

### Compliance Readiness

Support mapping of relevant requirements
to applicable frameworks and regulations.

Potential references include:

- LGPD
- BACEN
- CMN
- ISO Standards
- COSO
- COBIT

Compliance assessments require validation
against applicable requirements.

---

## MVP 11 - Audit Intelligence Platform

**Status: Planned**

### Objective

Support risk-based auditing through AI-assisted
planning, evidence analysis, testing,
continuous monitoring, and reporting.

### Audit Planning Agent

- Risk-Based Audit Planning
- Audit Scope Definition
- Audit Program Generation
- Audit Test Planning
- Control Mapping

### Controls Testing Agent

- Automated Control Testing
- Compliance Testing
- Control Effectiveness Assessment
- Exception Identification
- Test Evidence Documentation

### Evidence Agent

Supported sources:

- CSV
- Excel
- SQL Databases
- Corporate Documents
- Structured Operational Data

### Policy Assessment Agent

- Policy Interpretation
- Control Requirement Extraction
- Policy-to-Evidence Comparison
- Compliance Gap Identification

### Findings Agent

- Potential Audit Findings
- Evidence References
- Root Cause Hypotheses
- Risk Impact Assessment
- Recommendations
- Audit Report Drafting

### Continuous Audit

- Recurring Control Testing
- Continuous Control Monitoring
- Exception Detection
- Risk Indicators
- Alert Generation
- Historical Findings Analysis

### Human Oversight

Final audit conclusions, findings,
and recommendations remain subject
to authorized human review.

---

## MVP 12 - FinOps & Cost Intelligence

**Status: Planned**

### Objective

Monitor and optimize AI operating costs.

### Deliverables

- Token Tracking
- Inference Monitoring
- Compute Consumption
- Infrastructure Cost Tracking
- Model Cost Comparison
- Resource Utilization
- Cost Optimization
- ROI Indicators
- Cost-Aware Model Selection

---

## MVP 13 - Testing Agents & Synthetic Data Factory

**Status: Planned**

### Objective

Automate testing and enable controlled
generation of synthetic datasets.

### Testing Agent

- Test Case Generation
- Test Scenario Generation
- Automated Regression Testing
- API Testing
- Agent Behavior Testing

### Synthetic Data Agent

- Synthetic Dataset Generation
- Representative Test Data
- Dataset Augmentation
- Sensitive Data Risk Assessment
- Privacy Validation

### Evaluation Agent

- Model Scoring
- Dataset Validation
- Benchmark Execution
- Stress Testing
- Quality Reporting

Synthetic data must be assessed for
privacy risks and statistical suitability.

---

## MVP 14 - AI Red Team & Policy Engine

**Status: Planned**

### Objective

Evaluate AI security and enforce
governance policies during execution.

### AI Red Team

- Prompt Injection Testing
- Jailbreak Resistance Evaluation
- Data Leakage Detection
- Tool Permission Testing
- Security Regression Testing

### Policy Engine

- Policy Definition
- Permission Validation
- Tool Execution Policies
- Risk-Based Restrictions
- Policy Decision Logging

---

## MVP 15 - Human Feedback Intelligence

**Status: Planned**

### Objective

Introduce human feedback mechanisms
to improve AI quality.

### Deliverables

- Response Feedback
- Human Corrections
- Feedback Collection
- Feedback Analytics
- Quality Improvement Workflows
- Evaluation Dataset Enrichment
- Human Review Interfaces

---

## MVP 16 - MCP & Enterprise Integrations

**Status: Planned**

### Objective

Connect agents with enterprise systems
through standardized integration mechanisms.

### Deliverables

- MCP Client
- MCP Tool Registry
- Tool Permission Management
- PostgreSQL Integration
- SQL Server Integration
- REST API Integration
- SharePoint Integration
- ERP Integration
- CRM Integration

---

## MVP 17 - Knowledge Graph Intelligence

**Status: Planned**

### Objective

Introduce structured knowledge relationships
to enhance retrieval and agent reasoning.

### Deliverables

- Entity Extraction
- Relationship Discovery
- Knowledge Graph
- Graph-Based Retrieval
- Graph RAG
- Knowledge Navigation
- Entity Relationship Analysis

---

## MVP 18 - Enterprise AI Operating System

**Status: Planned**

### Objective

Unify the platform's intelligence capabilities
into an integrated enterprise AI ecosystem.

### Target Capabilities

- Conversational Intelligence
- Decision Intelligence
- Knowledge Intelligence
- Predictive Intelligence
- Prescriptive Intelligence
- Autonomous Agents
- Multi-Agent Orchestration
- Governance and Risk Management
- Continuous Auditing
- AI Evaluation
- Cost Intelligence
- Enterprise Integrations

---

## 7. Architectural Principles

The platform is designed around the following principles:

### Security by Design

Security controls should be incorporated
throughout the system lifecycle.

### Governance and Risk Awareness

AI-assisted decisions must operate
within defined governance boundaries.

### Explainability and Transparency

Results should clearly differentiate
facts, predictions, assumptions,
and recommendations.

### Auditability and Traceability

Relevant system decisions and actions
should be traceable.

### Human Oversight

High-impact decisions and sensitive actions
require appropriate human supervision.

### Cost Efficiency

AI capabilities should be designed
with computational efficiency and
operational sustainability in mind.

### Modular Architecture

Platform capabilities should evolve
through loosely coupled components.

### Scalability and Maintainability

Architecture decisions should support
future system evolution.

### Responsible AI

AI systems should be evaluated
against relevant ethical, security,
privacy, and governance requirements.

### Continuous Evaluation

AI quality and operational reliability
should be measured throughout development.

---

## 8. Getting Started

### Prerequisites

For local development:

- Python
- Node.js
- npm
- Angular CLI
- Ollama
- Llama 3.2

For containerized development:

- Docker
- Docker Compose
- Ollama running locally

### Clone the Repository

```bash
git clone https://github.com/rafaelrlima/conversational-agent-platform.git

cd conversational-agent-platform
```

### Download the LLM

```bash
ollama pull llama3.2
```

### Backend Setup

Windows PowerShell:

```powershell
cd backend

python -m venv .venv

.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt

uvicorn main:app --reload
```

Backend API:

http://localhost:8000

API Documentation:

http://localhost:8000/docs

### Frontend Setup

Open a second terminal:

```powershell
cd frontend\cap-frontend

npm install

npm start
```

Frontend:

http://localhost:4200

### Docker Setup

From the repository root:

```bash
docker compose build
```

Start containers:

```bash
docker compose up -d
```

Check container status:

```bash
docker compose ps
```

Stop containers:

```bash
docker compose down
```

### Ollama Connection

The backend supports an environment-variable-based
Ollama connection.

Local development:

```text
OLLAMA_HOST=http://localhost:11434
```

Docker development using host-based Ollama:

```text
OLLAMA_HOST=http://host.docker.internal:11434
```

Ollama must be running and reachable
from the backend environment.

---

## 9. Project Documentation

The repository maintains documentation for:

- Product Vision
- Architecture
- Requirements
- MVP Roadmap
- Architectural Decision Records
- Governance
- Risk Management
- Auditability
- Cost Management

Documentation evolves alongside each MVP.

### Documentation Structure

```text
docs/
├── 01-overview/
├── 02-requirements/
├── 03-architecture/
├── 04-roadmap/
├── 05-adrs/
├── 06-governance/
├── 07-risk/
├── 08-auditability/
├── 09-cost-management/
└── medium/
```

---

## 10. Development Approach

EADIP follows an incremental development strategy.

Each MVP includes:

1. Scope Definition
2. Architecture Review
3. Implementation
4. Functional Testing
5. Technical Validation
6. Documentation
7. Version Control
8. Release Review

Changes to architectural decisions
are recorded through ADRs.

The roadmap is periodically reviewed
to evaluate emerging technologies
and enterprise AI requirements.

---

## 11. Project Status

| Component | Status |
|---|---|
| Foundation | Completed |
| Conversational Agent | Completed |
| Docker Environment | Implemented |
| Decision Intelligence Agent | Planned |
| Analytics Visualization | Planned |
| Enterprise Knowledge / RAG | Planned |
| Predictive Intelligence | Planned |
| Multi-Agent Orchestration | Planned |
| Autonomous Agents | Planned |
| Governance & Risk | Planned |
| Continuous Auditing | Planned |
| AI Evaluation | Planned |
| Synthetic Data | Planned |
| Enterprise Integrations | Planned |

---

## 12. Project Maturity

EADIP is an evolving open-source project.

The currently implemented components
provide a functional foundation
for experimentation and development.

Advanced enterprise capabilities
remain subject to implementation,
testing, security validation,
and architectural review.

The platform should not be considered
production-ready solely based on its roadmap.

---

## 13. License

This project is distributed under
the terms specified in the LICENSE file.

---

## 14. Author

**Rafael Ribeiro de Lima**

[LinkedIn](https://www.linkedin.com/in/rafarlima/)

---