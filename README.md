# 🪷 Nyāya Neuro-Symbolic Reasoner for Classical Tamil Literary Knowledge

[![React 19](https://img.shields.io/badge/React-19.2-61DAFB?logo=react&logoColor=black)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-8.2-646CFF?logo=vite&logoColor=white)](https://vitejs.dev/)
[![Tailwind CSS v4](https://img.shields.io/badge/Tailwind_CSS-v4.3-38B2AC?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Neo4j](https://img.shields.io/badge/Neo4j-Aura%20%2F%20v5-008CC1?logo=neo4j&logoColor=white)](https://neo4j.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Tested with Playwright](https://img.shields.io/badge/Tested%20with-Playwright-45ba4b?logo=playwright&logoColor=white)](https://playwright.dev/)

An advanced **neuro-symbolic reasoning platform** that integrates ancient Indian epistemic logic (**Nyāya School of Philosophy** 🏛️) with modern artificial intelligence (**Knowledge Graphs** 🕸️, **Multilingual Semantic Retrieval** 🔍, and **Large Language Models** 🤖) to analyze, explain, and validate classical Tamil literature—centered on the foundational grammatical and poetics treatise, **Tolkāppiyam** (தொல்காப்பியம் 📜).

---

## 📑 Table of Contents

- [🌟 Overview & Research Motivation](#-overview--research-motivation)
- [✨ Key Features](#-key-features)
- [🧠 Theoretical Framework: Nyāya Epistemology](#-theoretical-framework-nyāya-epistemology)
  - [1. The Five-Stage Syllogism (Pañcāvayava 🏛️)](#1-the-five-stage-syllogism-pañcāvayava-🏛️)
  - [2. Fallacy Guard Engine (Hetvābhāsa Detection 🛡️)](#2-fallacy-guard-engine-hetvābhāsa-detection-🛡️)
  - [3. Epistemic Sources of Knowledge (Pramāṇas 👁️)](#3-epistemic-sources-of-knowledge-pramāṇas-👁️)
- [🏛️ System Architecture](#️-system-architecture)
- [🛠️ Technology Stack](#️-technology-stack)
- [📁 Project Structure](#-project-structure)
- [🚀 Quick Start Guide](#-quick-start-guide)
  - [📋 Prerequisites](#-prerequisites)
  - [🐍 Backend Setup (Python / Flask)](#-backend-setup-python--flask)
  - [⚛️ Frontend Setup (React / Vite)](#️-frontend-setup-react--vite)
- [⚙️ Environment Configuration](#️-environment-configuration)
- [📡 API Reference](#-api-reference)
- [🧪 Testing & Quality Assurance](#-testing--quality-assurance)
- [📜 Academic Attribution & License](#-academic-attribution--license)

---

## 🌟 Overview & Research Motivation

Classical Tamil texts like **Tolkāppiyam** encode rich, multi-layered linguistic rules, landscape poetics (*Tiṇai*), phonology (*Eḻuttu*), morphology and syntax (*Col*), and sociolinguistic conventions (*Poruḷ*). Standard black-box deep learning and pure LLM approaches often suffer from hallucinations, anachronistic interpretations, or lack of rigorous auditability.

This project bridges classical Indian philosophy with contemporary AI through a **hybrid neuro-symbolic framework**:

```
                    ┌────────────────────────────────────────────────────────┐
                    │  🤖 Neural Layer: LLMs + Dense Embeddings (BM25/MiniLM) │
                    │     • Bilingual semantic search (Tamil & English)      │
                    │     • Natural language explanation & context parsing   │
                    └───────────────────────────┬────────────────────────────┘
                                                │ Handshake & Grounding
                                                ▼
                    ┌────────────────────────────────────────────────────────┐
                    │  🏛️ Symbolic Layer: Nyāya Engine + Neo4j Graph DB      │
                    │     • 5-Stage Syllogistic Proofs (Pañcāvayava)         │
                    │     • Strict Defeasible Fallacy Guard (Hetvābhāsa)     │
                    │     • Verifiable Sūtra-Level Citations                 │
                    └────────────────────────────────────────────────────────┘
```

The result is an **explainable**, **auditable**, and **epistemically sound** platform capable of answering complex literary and grammatical queries with complete provenance down to specific sūtras (*Cūttiram* 📜).

---

## ✨ Key Features

- **🏛️ 5-Stage Nyāya Syllogism Generator**: Automatically derives structured formal proofs containing *Pratijñā* (Hypothesis), *Hetu* (Reason), *Udāharaṇa* (Example & Vyāpti), *Upanaya* (Application), and *Nigamana* (Conclusion).
- **🛡️ Defeasible Hetvābhāsa Guard**: Actively evaluates inferences against 5 classical Indian logic fallacies (*Savyabhicāra*, *Viruddha*, *Satpratipakṣa*, *Asiddha*, and *Bādhita*) before accepting conclusions.
- **🕸️ Dynamic Interactive Knowledge Graph**: D3.js and Canvas force-directed graph with real-time zooming, panning, node expansion, and bi-directional synchronization with retrieved evidence.
- **🌐 Bilingual Querying Engine**: First-class support for both classical/modern Tamil (e.g., அகத்திணை, புறத்திணை, மெய்ப்பாடு, உரிப்பொருள்) and English.
- **📚 Canonical 1,000-Query Benchmark**: Pre-packaged repository of 1,000 curated grammatical and poetic validation queries with ground-truth verification.
- **🌄 Classical Tiṇai Landscape Explorer**: Visual breakdown of classical Tamil poetics across the five landscapes (Kuriñci, Mullai, Marutam, Neytal, Pālai) with tripartite divisions (*Mutaṟporuḷ*, *Karupporuḷ*, *Uripporuḷ*).
- **📊 Real-Time Epistemic Metrics**: Live telemetry dashboard monitoring epistemic confidence scores, grounding percentages, and proof validation metrics.

---

## 🧠 Theoretical Framework: Nyāya Epistemology

### 1. The Five-Stage Syllogism (Pañcāvayava 🏛️)

Every query evaluated by the reasoning engine is structured into a rigorous 5-step inductive-deductive proof:

| Step | Sanskrit / Tamil Term | Role in the Reasoning Pipeline | Example from Tolkāppiyam |
| :---: | :--- | :--- | :--- |
| **1️⃣** | **Pratijñā** <br/> *(பிரதிஞ்ஞா / Proposition)* | The thesis or statement that needs to be established. | *Mullai tiṇai represents the forest pastoral landscape of patient waiting.* |
| **2️⃣** | **Hetu** <br/> *(ஹேது / Ground)* | The operative cause or textual evidence justifying the proposition. | *Because its Uripporuḷ is Iruttal (patient waiting) situated in the forest tract.* |
| **3️⃣** | **Udāharaṇa** <br/> *(உதாரணம் / Exemplar)* | Universal empirical example demonstrating invariant concomitance (*Vyāpti*). | *Wherever pastoral forest landscape is described, the sentiment is iruttal (e.g., Tol. Poruḷ 5).* |
| **4️⃣** | **Upanaya** <br/> *(உபநயம் / Application)* | Synthesis mapping the universal rule to the specific target query. | *The query under review matches the criteria established in the Akattiṇai division.* |
| **5️⃣** | **Nigamana** <br/> *(நிகமனம் / Conclusion)* | The final, validated conclusion derived from the preceding stages. | *Therefore, the classification of Mullai tiṇai is established and validated.* |

---

### 2. Fallacy Guard Engine (Hetvābhāsa Detection 🛡️)

Before a proof is rendered to the user, the reasoner tests the argument against the **five classical fallacies** (*Hetvābhāsas*):

```
                        ┌──────────────────────────────────────┐
                        │      🛡️ Hetvābhāsa Fallacy Guard      │
                        └──────────────────┬───────────────────┘
                                           │
         ┌───────────────┬─────────────────┼─────────────────┬───────────────┐
         ▼               ▼                 ▼                 ▼               ▼
   🔄 Savyabhicāra   ⚡ Viruddha     ⚖️ Satpratipakṣa    ❓ Asiddha       🚫 Bādhita
   (Erratic Reason)  (Contradictory) (Counterbalanced)  (Unestablished)  (Sublated Claim)
```

- **🔄 Savyabhicāra (Erratic Reason)**: The stated reason is not exclusively linked to the thesis and appears in incompatible contexts.
- **⚡ Viruddha (Contradictory Reason)**: The stated reason actually disproves the thesis it was intended to support.
- **⚖️ Satpratipakṣa (Counter-balanced)**: An equally strong canonical counter-argument exists in the text.
- **❓ Asiddha (Unestablished Reason)**: The premise relies on an unverified fact or an absent sūtra reference.
- **🚫 Bādhita (Sublated / Direct Clash)**: The conclusion directly contradicts an incontrovertible foundational sūtra definition.

---

### 3. Epistemic Sources of Knowledge (Pramāṇas 👁️)

The reasoner uses four valid means of knowledge acquisition (*Pramāṇas*):
- **👁️ Pratyakṣa (Direct Perception)**: Direct string and lexical matching of Tolkāppiyam verses and commentaries.
- **📐 Anumāna (Inference)**: Multi-hop graph traversal over relational paths in the Knowledge Graph.
- **🪞 Upamāna (Analogy / Comparison)**: Semantic similarity scores computed using multilingual sentence embeddings.
- **📜 Śabda (Verbal Testimony)**: Authoritative sūtra aphorisms and historical commentaries (Ilampuranar, Cenavaraiyar, Naccinarkkiniyar).

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    User([👤 User / Scholar]) -->|📝 Query in Tamil or English| UI[⚛️ React 19 + Tailwind v4 UI]
    
    subgraph Frontend [🖥️ Presentation & Visualization Layer]
        UI --> QueryView[🔍 Query Center & Bilingual Library]
        UI --> D3Graph[🕸️ Interactive D3 Knowledge Graph]
        UI --> ProofTrace[🏛️ Pañcāvayava 5-Stage Syllogism]
        UI --> Metrics[📊 Epistemic Meters & Fallacy Guards]
    end

    UI -->|⚡ REST API Requests| API[🐍 Flask 3.0 REST Backend]

    subgraph Backend [🧠 Neuro-Symbolic Core Engine]
        API --> LangService[🌐 Language & Query Router]
        LangService --> RetrievalEngine[🔎 Hybrid Retrieval: BM25 + Dense Embeddings]
        LangService --> NyayaEngine[⚙️ Nyāya Reasoner Engine]
        
        subgraph SymbolicLayer [🏛️ Symbolic Knowledge Core]
            NyayaEngine --> KG[(🕸️ Neo4j Aura / NetworkX KG)]
            NyayaEngine --> Vyapti[📐 Vyāpti Invariance Engine]
            NyayaEngine --> Hetvabhasa[🛡️ Hetvābhāsa Fallacy Guard]
        end
        
        subgraph NeuralLayer [🤖 Neural & Vector Core]
            RetrievalEngine --> VectorStore[(💾 Multilingual MiniLM Embeddings)]
            NyayaEngine --> LLM[🤖 LLM Synthesis: OpenRouter / Nemotron / Gemma]
        end
    end

    SymbolicLayer --> ProofOutput[📜 Grounded Proof & Verse Citations]
    NeuralLayer --> ProofOutput
    ProofOutput --> API
```

---

## 🛠️ Technology Stack

| Layer | Component | Technologies & Libraries |
| :--- | :--- | :--- |
| **🖥️ Frontend** | User Interface & State | **React 19**, **Vite 8**, React Router v7, React Context API |
| **🎨 Styling & UI** | Design System | **Tailwind CSS v4**, Lucide React Icons |
| **📊 Visualizations** | Graph & Analytics | **D3.js v7** (force-directed canvas), **Recharts v3** (telemetry charts) |
| **🐍 Backend** | Web Server & REST API | **Python 3.10+**, **Flask 3.0+**, Flask-CORS, Pydantic v2 |
| **🕸️ Knowledge Graph** | Graph Storage & Queries | **Neo4j Aura** (Official Driver v5.18+), **NetworkX v3** |
| **🔎 Information Retrieval** | Hybrid Search | **Rank-BM25** (lexical), **Sentence-Transformers** (`paraphrase-multilingual-MiniLM-L12-v2`) |
| **🤖 Language Models** | Reasoning Synthesis | **OpenRouter API** (Nemotron, Gemma, Mistral, OpenAI, Anthropic) |
| **🧪 Testing & CI** | Quality Assurance | **Playwright v1.64+** (E2E & benchmarks), **Pytest**, GitHub Actions |

---

## 📁 Project Structure

```text
├── 📂 .github/
│   └── 📂 workflows/
│       └── ⚙️ playwright.yml            # CI test runner pipeline
├── 📂 backend/
│   ├── 📂 api/
│   │   ├── 📂 routes/                   # REST endpoints (query, corpus, kg, reasoning)
│   │   └── 📄 responses.py              # Standardized API response formatters
│   ├── 📂 core/                         # Logging, custom exceptions, utilities
│   ├── 📂 database/                     # Neo4j connection pool & health monitors
│   ├── 📂 data/                         # Canonical Tolkāppiyam JSON datasets & indexes
│   ├── 📂 knowledge_graph/              # Graph schema ontology, Cypher queries, builders
│   ├── 📂 llm/                          # LLM provider abstractions & fallback handlers
│   ├── 📂 reasoning/                    # 🧠 Nyāya reasoning core
│   │   ├── 📄 nyaya_engine.py           # 5-stage syllogism coordinator
│   │   ├── 📄 premise_builder.py        # Graph premise extractor
│   │   ├── 📄 vyapti_identifier.py      # Universal concomitance engine
│   │   ├── 📄 validator.py              # Hetvābhāsa fallacy guard
│   │   └── 📄 confidence_evaluator.py   # Multi-factor epistemic confidence scorer
│   ├── 📂 retrieval/                    # BM25 & dense vector search services
│   ├── 📂 tests/                        # Backend unit & integration tests (Pytest)
│   ├── 📄 app.py                        # Flask application factory
│   ├── 📄 config.py                     # Central configuration loader
│   └── 📄 requirements.txt              # Python dependencies
├── 📂 public/                           # Static public assets
├── 📂 src/
│   ├── 📂 assets/                       # Images, logos, and illustrations
│   ├── 📂 components/
│   │   ├── 📂 common/                   # Reusable UI (D3 Knowledge Graph, Buttons, Cards)
│   │   ├── 📂 dashboard/                # Pancavayava cards, proof trace pipelines, evidence
│   │   │   └── 📂 overview/             # Tiṇai landscape explorer, Pramāṇa matrix, KPIs
│   │   └── 📂 layout/                   # Header & Sidebar navigation
│   ├── 📂 context/
│   │   └── 📄 ReasonerContext.jsx       # Global application state store
│   ├── 📂 data/
│   │   └── 📄 canonical_1000_queries.json # Curated 1,000 benchmark queries
│   ├── 📂 services/                     # Frontend API clients, graph normalization, language
│   ├── 📄 App.jsx                       # Application view router
│   └── 📄 main.jsx                      # React entrypoint
├── 📂 tests/                            # 🎭 Playwright test suite
│   ├── 📂 data/
│   │   └── 📄 tamil-queries.json        # Specialized Tamil benchmark inputs
│   ├── 📄 query-center.spec.js          # Core reasoning query tests
│   └── 📄 tamil-benchmark.spec.js       # Tamil linguistic validation tests
├── 📄 playwright.config.js              # Playwright configuration
├── 📄 package.json                      # Frontend dependencies & scripts
├── 📄 vite.config.js                    # Vite bundler configuration
└── 📄 README.md                         # Project documentation
```

---

## 🚀 Quick Start Guide

### 📋 Prerequisites

Before starting, ensure you have:
- 🟢 **Node.js** (v18.0.0 or higher) and **npm**
- 🐍 **Python** (v3.10 or higher) and **pip**
- 🌐 (Optional) A **Neo4j** database instance (local or [Neo4j Aura Free Cloud](https://neo4j.com/cloud/platform/aura-graph-database/))

---

### 🐍 Backend Setup (Python / Flask)

1. **Navigate to the backend directory**:
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment**:
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up backend environment variables**:
   Create a `.env` file inside `backend/`:
   ```env
   FLASK_ENV=development
   FLASK_DEBUG=True
   PORT=5000
   CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
   
   # Optional: AI Provider (e.g., OpenRouter)
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   OPENROUTER_MODEL=nvidia/nemotron-3-super-120b-a12b:free
   
   # Optional: Neo4j Aura Database
   NEO4J_URI=neo4j+s://your-db-id.databases.neo4j.io
   NEO4J_USERNAME=neo4j
   NEO4J_PASSWORD=your_neo4j_password
   ```

5. **Start the Flask backend**:
   ```bash
   python app.py
   ```
   *The API will be operational at `http://127.0.0.1:5000`.* 🚀

---

### ⚛️ Frontend Setup (React / Vite)

1. **Open a new terminal and navigate to the project root**:
   ```bash
   cd ..
   ```

2. **Install JavaScript dependencies**:
   ```bash
   npm install
   ```

3. **Configure the frontend environment**:
   Create a `.env` file in the root directory:
   ```env
   VITE_API_BASE_URL=http://127.0.0.1:5000
   ```

4. **Launch the development server**:
   ```bash
   npm run dev
   ```
   *Open your browser and navigate to `http://localhost:5173`.* ✨

---

## ⚙️ Environment Configuration

| Variable | Target | Purpose & Description | Default Value |
| :--- | :---: | :--- | :--- |
| `VITE_API_BASE_URL` | 🖥️ Frontend | Target URL for backend REST API | `http://127.0.0.1:5000` |
| `PORT` | 🐍 Backend | Port number for Flask server | `5000` |
| `FLASK_ENV` | 🐍 Backend | Runtime environment (`development` / `production`) | `development` |
| `CORS_ORIGINS` | 🐍 Backend | Permitted origins for Cross-Origin requests | `http://localhost:5173,...` |
| `CORPUS_NAME` | 🐍 Backend | Target classical literature corpus | `Tolkāppiyam` |
| `MIN_CONFIDENCE_THRESHOLD` | 🐍 Backend | Minimum epistemic confidence required for acceptance | `0.75` (75%) |
| `MAX_HETVABHASA_TOLERANCE` | 🐍 Backend | Maximum allowable fallacy score before rejection | `0.05` (5%) |
| `EMBEDDING_MODEL_NAME` | 🐍 Backend | HuggingFace sentence embedding model | `paraphrase-multilingual-MiniLM-L12-v2` |
| `OPENROUTER_API_KEY` | 🐍 Backend | API key for OpenRouter generative LLM calls | *(Optional)* |
| `NEO4J_URI` | 🐍 Backend | Bolt connection URI for Neo4j instance | *(Optional)* |

---

## 📡 API Reference

The backend provides clean, RESTful JSON endpoints under `/api/`:

| Method | Endpoint | Description |
| :---: | :--- | :--- |
| `GET` | `/api/health` 🩺 | Comprehensive health check (sūtra counts, Neo4j status, engine readiness) |
| `GET` | `/api/health/neo4j` 🕸️ | Dedicated Neo4j connectivity and latency check |
| `POST` | `/api/query` 🧠 | **Primary inference endpoint**: Parses queries, executes retrieval, generates Pañcāvayava proofs, and applies Hetvābhāsa fallacy guards |
| `GET` | `/api/corpus/sutras` 📜 | Paginated inspection of canonical Tolkāppiyam verses with commentaries |
| `GET` | `/api/kg/subgraph` 🕸️ | Fetches dynamic subgraphs centered around entities or *Tiṇai* landscapes |
| `POST` | `/api/reasoning/validate` 🛡️ | Directly evaluates an inference against the Hetvābhāsa fallacy rules |
| `GET` | `/api/analytics/summary` 📊 | Summary metrics of query accuracy, fallacy rejection rates, and coverage |

---

## 🧪 Testing & Quality Assurance

### 🎭 End-to-End Testing (Playwright)

The project includes automated integration tests and a dedicated Tamil linguistic benchmark:

```bash
# 🧪 Run all tests headlessly
npx playwright test

# 🖥️ Run tests in interactive UI mode
npx playwright test --ui

# 📜 Run the dedicated Tamil benchmark test suite
npx playwright test tests/tamil-benchmark.spec.js
```

### 🐍 Backend Tests (Pytest)

```bash
cd backend
pytest
```

---

## 📜 Academic Attribution & License

This system was created as part of an advanced research initiative bridging **classical Indian epistemology (Nyāya)** and **Tamil digital humanities (Tolkāppiyam)**.

```bibtex
@software{nyaya_tolkappiyam_reasoner,
  title  = {Nyāya-Inspired Neuro-Symbolic Reasoner for Classical Tamil Literary Knowledge},
  author = {Dharun Kumar S H},
  year   = {2026},
  note   = {A hybrid system combining Pañcāvayava syllogisms, Hetvābhāsa guards, and Multilingual Knowledge Graphs}
}
```
