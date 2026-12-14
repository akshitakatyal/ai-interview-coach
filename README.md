# AI Interview Coach

[![GitHub Repository](https://img.shields.io/badge/GitHub-akshitakatyal%2Fai--interview--coach-181717?style=for-the-badge&logo=github)](https://github.com/akshitakatyal/ai-interview-coach)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![Spring Boot](https://img.shields.io/badge/Spring_Boot-4.0-6DB33F?style=for-the-badge&logo=springboot&logoColor=white)](https://spring.io/projects/spring-boot)
[![FastAPI](https://img.shields.io/badge/FastAPI-Python_3.11-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-0467DF?style=for-the-badge)](https://github.com/facebookresearch/faiss)

> A full-stack, multi-service Generative AI interview preparation platform combining **React 19**, **Spring Boot (Java 21)**, **FastAPI (Python 3.11)**, **FAISS RAG**, **multi-agent orchestration**, **Google Gemini 2.5 Flash**, and **PostgreSQL**.

---

## 1. Project Overview

**AI Interview Coach** is an end-to-end technical interview preparation and career coaching platform designed around a decoupled microservice architecture:

- **React 19 + Vite SPA (`frontend/`)**: Provides JWT-protected user workflows including a telemetry analytics dashboard, resume ATS analyzer, company-aware RAG chat assistant, interactive multi-step mock interview simulator, granular answer evaluator, interview history ledger, and AI career roadmap advisor.
- **Spring Boot Core API (`backend/`)**: Handles user registration and authentication (BCrypt + stateless JWT), user profile management, resume PDF file storage and metadata persistence, chat memory persistence, interview result logging, analytics aggregation, and REST bridging to the AI engine.
- **FastAPI AI Microservice (`backend/ai-service/`)**: Executes PDF parsing with PyMuPDF, semantic chunking and Gemini embeddings (`models/text-embedding-004`), in-memory FAISS L2 vector retrieval, specialized multi-agent routing, and structured JSON generation via Google Gemini (`gemini-2.5-flash`).

---

## 2. Problem Statement

Technical candidates preparing for software engineering interviews often face fragmented preparation tools:

1. **Generic question banks** do not adapt to the candidate's actual resume, projects, or target company engineering culture.
2. **Lack of structured rubric feedback** makes it hard to measure technical accuracy versus communication clarity across mock rounds.
3. **No longitudinal tracking** across practice attempts leaves candidates unable to see score trends or skill gaps over time.
4. **Disconnected career planning** forces candidates to manually translate missing interview concepts into learning roadmaps and portfolio projects.

AI Interview Coach unifies resume-grounded Retrieval-Augmented Generation (RAG), company-aware mock simulations, structured rubric scoring, and PostgreSQL-backed progress analytics in a single platform.

---

## 3. Key Features

- **JWT Authentication & Protected Routes**: Account signup and login backed by BCrypt password hashing and stateless HS256 JWT tokens (`JwtFilter` + `JwtService` + React `ProtectedRoute`).
- **Telemetry Analytics Dashboard**: Real-time KPI cards (total interviews, average technical score, average communication score, most-practiced target company), score trend line charts, and company distribution pie charts powered by Recharts.
- **ATS Resume Analyzer**: Uploads PDF resumes to extract text via PyMuPDF (`fitz`) and returns structured JSON containing an ATS score, strengths, weaknesses, and actionable suggestions.
- **RAG-Powered Company-Aware Chat**: Chunks uploaded resumes, embeds them with Gemini `models/text-embedding-004`, indexes vectors in FAISS, and tailors responses to target companies (e.g., Amazon leadership principles/scalability, Google DSA/optimization, Microsoft backend/cloud).
- **Interactive Mock Interview Simulator**: Three-stage simulation workflow (configuration -> sequential Q&A session -> automated evaluation & PostgreSQL analytics sync) tailored by role, company, and difficulty tier.
- **Granular Answer Evaluation Matrix**: Evaluates answers across `technical_score`, `communication_score`, `strengths`, `weaknesses`, `missing_concepts`, and `improvement_suggestions`, automatically saving scores to PostgreSQL.
- **Interview History Ledger**: Tabular history view with status badges (`Strong Pass`, `Borderline`, `Needs Review`) derived from saved evaluation records.
- **Strategic AI Career Advisor**: Compares current skills and experience tier against a target role to generate missing skills, certifications, portfolio project ideas, phased learning milestones, and strategic advice.
- **Multi-Agent Orchestrator Endpoint**: Centralized `POST /agent` dispatcher routing requests to specialized `resume`, `interview`, `feedback`, and `career` agents.

---

## 4. Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | ![React](https://img.shields.io/badge/React-19.2-61DAFB?style=flat-square&logo=react&logoColor=black) ![Vite](https://img.shields.io/badge/Vite-8-646CFF?style=flat-square&logo=vite&logoColor=white) ![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v4-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white) ![React Router](https://img.shields.io/badge/React_Router-7-CA4245?style=flat-square&logo=reactrouter&logoColor=white) ![Axios](https://img.shields.io/badge/Axios-1.16-5A29E4?style=flat-square&logo=axios&logoColor=white) ![Recharts](https://img.shields.io/badge/Recharts-3.8-22B5BF?style=flat-square) |
| **Core Backend** | ![Java](https://img.shields.io/badge/Java-21-ED8B00?style=flat-square&logo=openjdk&logoColor=white) ![Spring Boot](https://img.shields.io/badge/Spring_Boot-4.0.6-6DB33F?style=flat-square&logo=springboot&logoColor=white) ![Spring Security](https://img.shields.io/badge/Spring_Security-JWT-6DB33F?style=flat-square&logo=springsecurity&logoColor=white) ![Hibernate](https://img.shields.io/badge/Spring_Data_JPA-Hibernate-59666C?style=flat-square&logo=hibernate&logoColor=white) ![Maven](https://img.shields.io/badge/Maven-Wrapper-C71A36?style=flat-square&logo=apachemaven&logoColor=white) |
| **AI Microservice** | ![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-Uvicorn-009688?style=flat-square&logo=fastapi&logoColor=white) ![Gemini](https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=flat-square&logo=google&logoColor=white) ![FAISS](https://img.shields.io/badge/FAISS-CPU-0467DF?style=flat-square) ![PyMuPDF](https://img.shields.io/badge/PyMuPDF-fitz-2C5BB4?style=flat-square) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) |
| **Database & DevOps** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-HikariCP-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-Multi--Stage-2496ED?style=flat-square&logo=docker&logoColor=white) ![Render](https://img.shields.io/badge/Render-Blueprint-46E3B7?style=flat-square&logo=render&logoColor=black) |

---

## 5. System Architecture

```mermaid
flowchart TB
    User["Candidate Browser"]
    FE["React 19 + Vite Frontend (Tailwind CSS, Recharts, Axios)"]
    SB["Spring Boot Core API (Java 21, Spring Security JWT, JPA/Hibernate)"]
    AI["FastAPI AI Microservice (Python 3.11, Uvicorn)"]
    DB[("PostgreSQL Database")]
    FAISS[("FAISS In-Memory Vector Index")]
    GEMINI["Google Gemini API (gemini-2.5-flash & text-embedding-004)"]
    FS["Local / Container Upload Storage"]

    User --> FE
    FE -->|"Auth, Analytics & History (JWT Bearer)"| SB
    FE -->|"Resume Analysis, Chat, Interview Gen, Eval, Career"| AI
    SB -->|"JDBC / JPA (HikariCP)"| DB
    SB -->|"RestTemplate Bridge (AiServiceClient)"| AI
    SB -->|"PDF Persistence"| FS
    AI -->|"Vector Indexing & Similarity Search"| FAISS
    AI -->|"LLM Generation & Embeddings"| GEMINI
```

---

## 6. Complete Working Flow

1. **Authentication**:
   - The user creates an account via `POST /api/auth/signup` (`Signup.jsx` -> `AuthController` -> `AuthService`), which hashes the password with `BCryptPasswordEncoder` and stores a `User` (`Role.USER`).
   - On login (`POST /api/auth/login`), `JwtService` issues an HS256 JWT token, which the frontend stores in `localStorage` and attaches automatically via the Axios request interceptor in `frontend/src/services/api.js`.
2. **Resume Ingestion & Analysis**:
   - In `ResumeAnalysis.jsx`, uploading a PDF posts multipart form data to `POST /analyze-resume` on FastAPI, returning ATS score, strengths, weaknesses, and suggestions.
   - Uploading via `POST /rag-ingest` extracts PDF text with PyMuPDF, splits it into 500-character chunks, embeds each chunk, and loads them into the FAISS `IndexFlatL2` vector store.
   - Spring Boot also provides `POST /api/resumes/upload` to store PDF files on disk and record `Resume` metadata per `User` in PostgreSQL.
3. **Company-Aware Coaching & Mock Interviews**:
   - `Chat.jsx` queries `GET /chat?query=...&company=...`, retrieving the top-k matching resume chunks from FAISS and prompting Gemini with company-specific focus rules.
   - `InterviewGenerator.jsx` calls `POST /generate-interview` (role, company, difficulty), parses generated questions into an interactive step-by-step session, submits answers to `POST /evaluate-answer`, and persists resulting scores to PostgreSQL via `POST /analytics/save`.
4. **Evaluation, History & Career Strategy**:
   - `AnswerEvaluation.jsx` evaluates standalone question/answer pairs and saves metrics (`technicalScore`, `communicationScore`, `strengths`, `weaknesses`) via Spring Boot `POST /analytics/save`.
   - `Dashboard.jsx` and `InterviewHistory.jsx` query `GET /analytics/overview` and `GET /api/interviews/results` to render score trends, company distribution charts, and evaluation logs.
   - `CareerAdvisor.jsx` posts role, skills, and experience level to `POST /career-advice` for a structured skill-gap roadmap.

---

## 7. RAG Pipeline Explanation

The Retrieval-Augmented Generation pipeline lives in `backend/ai-service/rag/` and `backend/ai-service/main.py`:

```mermaid
flowchart LR
    PDF["Uploaded Resume PDF"] --> FITZ["PyMuPDF Text Extraction (fitz)"]
    FITZ --> CHUNK["Fixed-Window Chunking (chunk_size = 500 chars)"]
    CHUNK --> EMB["Gemini Embeddings (models/text-embedding-004)"]
    EMB --> INDEX["FAISS IndexFlatL2 (float32 vectors)"]
    QUERY["User Query / Target Role"] --> QEMB["Query Embedding"]
    QEMB --> SEARCH["FAISS L2 Top-K Search (k = 3)"]
    INDEX --> SEARCH
    SEARCH --> CTX["Retrieved Resume Chunks"]
    CTX --> LLM["Gemini 2.5 Flash Grounded Prompt"]
```

- **Extraction (`main.py`)**: Reads uploaded PDF bytes in memory and concatenates `page.get_text()` across pages using `fitz.open(stream=pdf_bytes, filetype="pdf")`.
- **Chunking (`rag/chunking.py`)**: `chunk_text(text, chunk_size=500)` splits raw text into sequential 500-character segments.
- **Embeddings (`rag/embedding.py`)**: `create_embeddings(chunks)` calls `genai.embed_content(model="models/text-embedding-004", content=chunk)` via the Gemini API to avoid loading local PyTorch/HuggingFace weights (keeping memory footprint low for free-tier containers). If no API key is configured or the API call fails, a deterministic SHA-256-seeded 768-dimension `float32` fallback vector is generated.
- **Vector Store (`rag/vector_store.py`)**: `store_embeddings` builds a `faiss.IndexFlatL2` index from `np.float32` vectors and retains `stored_chunks` in memory; `search(query_embedding, top_k=3)` returns up to `top_k` matching chunks safely filtered against valid indices.

---

## 8. Multi-Agent Architecture

The FastAPI service implements a modular agent routing layer in `backend/ai-service/agents/`:

```mermaid
flowchart TD
    REQ["POST /agent (agent_type, data)"] --> VAL{"Validate Required Payload Keys"}
    VAL --> ORCH["orchestrator.py: route_agent(agent_type, data)"]
    ORCH -->|"agent_type == 'resume'"| RA["resume_agent.py (analyze_resume_agent)"]
    ORCH -->|"agent_type == 'interview'"| IA["interview_agent.py (interview_agent)"]
    ORCH -->|"agent_type == 'feedback'"| FA["feedback_agent.py (feedback_agent)"]
    ORCH -->|"agent_type == 'career'"| CA["career_agent.py (career_agent)"]
    RA & IA & FA & CA --> MC["model_config.py (generate_text -> Gemini 2.5 Flash)"]
```

| Agent | Module | Required Input Keys | Responsibility |
| :--- | :--- | :--- | :--- |
| **Resume Agent** | `agents/resume_agent.py` | `resume_text` | Evaluates ATS score, strengths, weaknesses, and improvements |
| **Interview Agent** | `agents/interview_agent.py` | `context`, `role`, `company`, `difficulty` | Generates technical, HR, project, and system design questions |
| **Feedback Agent** | `agents/feedback_agent.py` | `question`, `answer` | Evaluates technical accuracy, communication, missing concepts, and fixes |
| **Career Agent** | `agents/career_agent.py` | `resume_context`, `target_role` | Recommends missing skills, roadmap, certifications, and projects |

---

## 9. Backend & AI Microservice Communication

Spring Boot communicates with the Python FastAPI service through `AiServiceClient.java` using Spring's `RestTemplate` and the configurable base URL `ai.service.url` (`AI_SERVICE_URL`, defaulting to `http://127.0.0.1:8000`):

- **`healthCheck()`** -> `GET {AI_SERVICE_URL}/health` (exposed via `GET /ai/test`)
- **`askQuestion(query, company)`** -> `GET {AI_SERVICE_URL}/chat?query=...&company=...` (exposed via `POST /chat`, wrapped with PostgreSQL `ChatMemoryService` persistence for both `"user"` and `"assistant"` messages)
- **`generateInterview(role, company, difficulty)`** -> `POST {AI_SERVICE_URL}/generate-interview?role=...&company=...&difficulty=...` (exposed via `POST /interview/generate`)
- **`evaluateAnswer(question, answer)`** -> `POST {AI_SERVICE_URL}/evaluate-answer` with `application/x-www-form-urlencoded` body (exposed via `POST /evaluation`)

In addition, the React frontend imports `AI_BASE_URL` (`VITE_AI_URL`) in `src/services/api.js` for direct low-latency calls to FastAPI during resume upload, chat, interview generation, answer evaluation, and career advising, while using the JWT-authenticated `api` Axios client (`VITE_API_URL`) for auth, analytics, and interview history on Spring Boot.

---

## 10. Database Architecture

Spring Data JPA manages four entities backed by PostgreSQL (`DatabaseConfig.java` supports both Render-style `DATABASE_URL` URIs and standard `SPRING_DATASOURCE_URL` JDBC URLs via HikariCP):

```mermaid
erDiagram
    USERS ||--o{ RESUMES : "uploads"
    USERS {
        bigint id PK
        string name
        string email UK
        string password
        string role
    }
    RESUMES {
        bigint id PK
        string file_name
        string file_type
        string file_path
        timestamp uploaded_at
        bigint user_id FK
    }
    INTERVIEW_RESULT {
        bigint id PK
        string company
        string role
        int technical_score
        int communication_score
        text strengths
        text weaknesses
    }
    CHAT_MESSAGE {
        bigint id PK
        string role
        text message
        string session_id
    }
```

---

## 11. Project Folder Structure

```text
ai-interview-coach/
├── .gitignore
├── LICENSE
├── README.md
├── render.yaml                             # Render Blueprint (4 managed services)
├── backend/
│   ├── .env.example                        # Spring Boot environment variable template
│   ├── .gitattributes
│   ├── .gitignore
│   ├── Dockerfile                          # Multi-stage Maven + Temurin JRE 21 build
│   ├── mvnw / mvnw.cmd                     # Maven Wrapper
│   ├── pom.xml                             # Spring Boot 4.0.6, JPA, Security, JJWT, PostgreSQL
│   ├── uploads/                            # Local PDF upload storage (.gitkeep)
│   ├── src/
│   │   ├── main/
│   │   │   ├── java/com/anshika/backend/
│   │   │   │   ├── BackendApplication.java
│   │   │   │   ├── client/AiServiceClient.java
│   │   │   │   ├── config/
│   │   │   │   │   ├── DatabaseConfig.java
│   │   │   │   │   └── SecurityConfig.java
│   │   │   │   ├── controller/
│   │   │   │   │   ├── AiTestController.java
│   │   │   │   │   ├── AnalyticsController.java
│   │   │   │   │   ├── AuthController.java
│   │   │   │   │   ├── ChatController.java
│   │   │   │   │   ├── EvaluationController.java
│   │   │   │   │   ├── InterviewController.java
│   │   │   │   │   ├── ResumeController.java
│   │   │   │   │   ├── TestController.java
│   │   │   │   │   └── UserController.java
│   │   │   │   ├── dto/                    # Request & response payloads
│   │   │   │   ├── entity/                 # User, Resume, InterviewResult, ChatMessage, Role
│   │   │   │   ├── repository/             # Spring Data JPA repositories
│   │   │   │   ├── security/               # JwtFilter, JwtService
│   │   │   │   └── service/                # AuthService, AnalyticsService, ChatMemoryService, ResumeService
│   │   │   └── resources/application.properties
│   │   └── test/java/com/anshika/backend/BackendApplicationTests.java
│   └── ai-service/
│       ├── .env.example                    # FastAPI AI service env template
│       ├── .gitignore
│       ├── Dockerfile                      # Python 3.11-slim + build-essential + swig
│       ├── Procfile
│       ├── requirements.txt
│       ├── main.py                         # FastAPI routes, CORS, RAG & Gemini integration
│       ├── model_config.py                 # Shared Gemini model initialization
│       ├── test_models.py                  # Helper script to list Gemini models
│       ├── agents/
│       │   ├── orchestrator.py             # Agent router
│       │   ├── resume_agent.py
│       │   ├── interview_agent.py
│       │   ├── feedback_agent.py
│       │   └── career_agent.py
│       └── rag/
│           ├── chunking.py
│           ├── embedding.py
│           └── vector_store.py
└── frontend/
    ├── .env.example                        # Vite frontend env template
    ├── .gitignore
    ├── eslint.config.js
    ├── index.html
    ├── package.json
    ├── vite.config.js
    ├── public/
    └── src/
        ├── App.jsx
        ├── index.css
        ├── main.jsx
        ├── components/
        │   ├── LoadingSpinner.jsx
        │   └── Sidebar.jsx
        ├── pages/
        │   ├── AnswerEvaluation.jsx
        │   ├── CareerAdvisor.jsx
        │   ├── Chat.jsx
        │   ├── Dashboard.jsx
        │   ├── InterviewGenerator.jsx
        │   ├── InterviewHistory.jsx
        │   ├── Login.jsx
        │   ├── ResumeAnalysis.jsx
        │   └── Signup.jsx
        ├── routes/ProtectedRoute.jsx
        └── services/
            ├── api.js
            └── authService.js
```

---

## 12. Installation Prerequisites

- **Java**: JDK 21+ (Eclipse Temurin 21 recommended)
- **Maven**: 3.9+ (or use the included `./mvnw` / `mvnw.cmd` wrapper)
- **Python**: 3.10 or 3.11
- **Node.js**: 18+ (tested with Node v26 / npm 11)
- **PostgreSQL**: 13+ (or 16 for production parity)
- **Google Gemini API Key**: Generate one at [Google AI Studio](https://aistudio.google.com/app/apikey)

---

## 13. Step-by-Step Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/akshitakatyal/ai-interview-coach.git
cd ai-interview-coach
```

### 2. Create the PostgreSQL Database
```sql
CREATE DATABASE interview_coach;
```

### 3. Start the Python AI Microservice (Port `8000`)
```bash
cd backend/ai-service
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

python -m venv venv
# Linux/macOS:
source venv/bin/activate
# Windows (PowerShell):
# .\venv\Scripts\Activate.ps1

pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 4. Start the Spring Boot Core Backend (Port `8080`)
```bash
cd backend
cp .env.example .env
# Export environment variables (or configure your IDE run configuration)
```
On Linux/macOS:
```bash
export SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/interview_coach
export SPRING_DATASOURCE_USERNAME=postgres
export SPRING_DATASOURCE_PASSWORD=your_postgres_password
./mvnw spring-boot:run
```
On Windows (PowerShell):
```powershell
$env:SPRING_DATASOURCE_URL="jdbc:postgresql://localhost:5432/interview_coach"
$env:SPRING_DATASOURCE_USERNAME="postgres"
$env:SPRING_DATASOURCE_PASSWORD="your_postgres_password"
.\mvnw.cmd spring-boot:run
```

### 5. Start the React Frontend (Port `5173`)
```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```
Open `http://localhost:5173` in your browser.

---

## 14. Environment Variable Configuration

### AI Service (`backend/ai-service/.env`)
| Variable | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `GEMINI_API_KEY` | Yes | — | Google Gemini API key for generation & embeddings |
| `GEMINI_MODEL` | No | `gemini-2.5-flash` | Gemini model identifier |
| `PORT` | No | `8000` | FastAPI Uvicorn listening port |

### Spring Boot Backend (`backend/.env` / Shell Env)
| Variable | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `PORT` | No | `8080` | Spring Boot HTTP port |
| `SPRING_DATASOURCE_URL` | No | `jdbc:postgresql://localhost:5432/interview_coach` | PostgreSQL JDBC URL |
| `SPRING_DATASOURCE_USERNAME` | No | `anshika` | PostgreSQL username |
| `SPRING_DATASOURCE_PASSWORD` | No | `""` | PostgreSQL password |
| `DATABASE_URL` | Cloud | — | Optional `postgres://` or `postgresql://` URI (overrides JDBC defaults) |
| `AI_SERVICE_URL` | No | `http://127.0.0.1:8000` | URL of the FastAPI AI service |
| `UPLOAD_DIR` | No | `uploads` | Directory for uploaded resume PDFs |
| `MAX_UPLOAD_SIZE` | No | `5MB` | Multipart upload size limit |
| `JWT_SECRET` | Prod | Ephemeral HS256 key | Optional persistent JWT signing secret across restarts |

### React Frontend (`frontend/.env`)
| Variable | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `VITE_API_URL` | No | `http://localhost:8080` | Spring Boot Backend base URL |
| `VITE_AI_URL` | No | `http://localhost:8000` | FastAPI AI Engine base URL |

---

## 15. API Documentation

### Spring Boot Backend (`http://localhost:8080`)
| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/auth/signup` | Public | Register a new user (`name`, `email`, `password`) |
| `POST` | `/api/auth/login` | Public | Authenticate user and receive `{ token, name }` |
| `GET` | `/api/user/profile` | JWT | Fetch authenticated user's profile |
| `POST` | `/api/resumes/upload` | Public | Upload and persist a PDF resume (`userId`, `file`) |
| `GET` | `/api/resumes/all/{userId}` | Public | List uploaded resumes for a user |
| `DELETE` | `/api/resumes/{id}` | Public | Delete a stored resume file and record |
| `POST` | `/chat` | Public | Save chat turn to PostgreSQL and forward query to AI service |
| `POST` | `/interview/generate` | JWT | Generate interview questions via AI service |
| `POST` | `/evaluation` | JWT | Evaluate an answer via AI service |
| `POST` | `/analytics/save` | Public | Persist `InterviewResult` scores in PostgreSQL |
| `GET` | `/analytics/overview` | Public | Fetch aggregated KPIs, score trends, and company distribution |
| `GET` | `/api/interviews/results` | Public | Fetch all archived interview results |
| `GET` | `/api/test` | Public | Backend health check |
| `GET` | `/ai/test` | Public | Proxy health check to FastAPI `/health` |

### FastAPI AI Microservice (`http://localhost:8000`)
| Method | Endpoint | Input | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/health` | — | Service readiness probe |
| `POST` | `/analyze-resume` | `file` (PDF) | Extracts PDF text and returns ATS score, strengths, weaknesses, suggestions |
| `POST` | `/rag-ingest` | `file` (PDF) | Chunks PDF, creates Gemini embeddings, and stores in FAISS |
| `GET` | `/rag-search` | `query` | Searches FAISS vector index for matching resume chunks |
| `GET` | `/chat` | `query`, `company` | Company-aware RAG coaching response |
| `POST` | `/generate-interview` | `role`, `company`, `difficulty` | Generates technical, HR, project, and resume-based questions |
| `POST` | `/evaluate-answer` | Form: `question`, `answer` | Evaluates response and returns structured JSON scores & feedback |
| `POST` | `/career-advice` | Form: `target_role`, `current_skills`, `experience_level` | Generates skill gap analysis, certifications, projects, and roadmap |
| `POST` | `/agent` | Query `agent_type` + JSON body | Routes requests across `resume`, `interview`, `feedback`, and `career` agents |

---

## 16. Screenshots

> Screenshots can be added under `docs/screenshots/` after running the application locally or deploying to Render.

| View | Preview Placeholder |
| :--- | :--- |
| **Login & Authentication** | *Add screenshot: `docs/screenshots/login.png`* |
| **Telemetry Dashboard** | *Add screenshot: `docs/screenshots/dashboard.png`* |
| **Resume ATS Analyzer** | *Add screenshot: `docs/screenshots/resume-analysis.png`* |
| **Mock Interview Simulator** | *Add screenshot: `docs/screenshots/interview-simulator.png`* |
| **Answer Evaluator & Career Advisor** | *Add screenshot: `docs/screenshots/career-advisor.png`* |

---

## 17. Deployment Instructions (Docker & Render)

### Render Blueprint (`render.yaml`)
1. Push this repository to GitHub.
2. In the [Render Dashboard](https://dashboard.render.com), choose **New + > Blueprint** and select `ai-interview-coach`.
3. Render automatically provisions all four components defined in `render.yaml`:
   - `ai-interview-coach-ai` (Docker Web Service from `./backend/ai-service`)
   - `ai-interview-coach-backend` (Docker Web Service from `./backend`, linked to PostgreSQL and AI service)
   - `ai-interview-coach-frontend` (Static Site from `./frontend` with SPA rewrite `/* -> /index.html`)
   - `ai-interview-coach-db` (Managed PostgreSQL database `interview_coach`)
4. Configure required secret environment variables in Render:
   - `GEMINI_API_KEY` on `ai-interview-coach-ai`
   - `JWT_SECRET` (recommended) on `ai-interview-coach-backend`
   - `VITE_API_URL` and `VITE_AI_URL` on `ai-interview-coach-frontend` pointing to the deployed backend and AI service URLs.

### Local Docker Builds
```bash
# Build FastAPI AI Engine image
docker build -t ai-interview-coach-ai ./backend/ai-service

# Build Spring Boot Backend image
docker build -t ai-interview-coach-backend ./backend
```

---

## 18. Future Improvements

- **User-Scoped Analytics & History**: Filter `AnalyticsController` and `InterviewResult` records by the authenticated JWT user (`@ManyToOne User`) instead of global/default user queries.
- **Persistent Vector Storage**: Replace in-memory FAISS storage with disk-backed FAISS indices or `pgvector` inside PostgreSQL so resume embeddings survive service restarts.
- **Unified API Gateway Routing**: Route all frontend AI requests through Spring Boot controllers (or an API gateway) so all endpoints sit behind a single origin and JWT security boundary.
- **Automated Test Suite**: Add Spring Boot integration tests using Testcontainers/H2, FastAPI `pytest` unit tests with mocked Gemini clients, and React Testing Library component specs.
- **Voice & Real-Time Streaming**: Integrate Web Speech API / audio transcription and SSE token streaming for realistic live mock interviews.

---

## 19. License & Acknowledgements

- **License**: Released under the [MIT License](LICENSE).
- **Author**: [Akshita Katyal](https://github.com/akshitakatyal)
- **Acknowledgements**: Built with Google Gemini API, FastAPI, FAISS, Spring Boot, PostgreSQL, React, Tailwind CSS, and Recharts.
