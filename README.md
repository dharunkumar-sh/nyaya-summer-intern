# Nyāya Neuro-Symbolic Reasoner for Classical Tamil Literary Knowledge

[![React 19](https://img.shields.io/badge/React-19.2-61DAFB?logo=react&logoColor=black)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-8.2-646CFF?logo=vite&logoColor=white)](https://vitejs.dev/)
[![Tailwind CSS v4](https://img.shields.io/badge/Tailwind_CSS-v4.3-38B2AC?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Neo4j](https://img.shields.io/badge/Neo4j-Aura%20%2F%20v5-008CC1?logo=neo4j&logoColor=white)](https://neo4j.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Tested%20with-Playwright-45ba4b?logo=playwright&logoColor=white)](https://playwright.dev/)

An advanced **neuro-symbolic reasoning platform** that integrates ancient Indian epistemic logic (**Nyāya School of Philosophy**) with modern artificial intelligence (Knowledge Graphs, Multilingual Semantic Retrieval, and Large Language Models) to analyze, explain, and validate classical Tamil literature—centered on the foundational grammatical and poetics treatise, **Tolkāppiyam** (தொல்காப்பியம்).

---

## 📑 Table of Contents

- [Overview & Research Motivation](#-overview--research-motivation)
- [Key Features](#-key-features)
- [Theoretical Framework: Nyāya Epistemology](#-theoretical-framework-nyāya-epistemology)
  - [The Five-Stage Syllogism (Pañcāvayava)](#1-five-stage-syllogism-pañcāvayava)
  - [Fallacy Guard Engine (Hetvābhāsa Detection)](#2-fallacy-guard-engine-hetvābhāsa-detection)
  - [Epistemic Sources of Knowledge (Pramāṇas)](#3-epistemic-sources-of-knowledge-pramāṇas)
- [System Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
- [Directory Structure](#-directory-structure)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Backend Setup (Python / Flask)](#backend-setup-python--flask)
  - [Frontend Setup (React / Vite)](#frontend-setup-react--vite)
- [Environment Configuration](#-environment-configuration)
- [API Reference](#-api-reference)
- [Testing & Quality Assurance](#-testing--quality-assurance)
- [Authors & Acknowledgments](#-authors--acknowledgments)

---

## 🌟 Overview & Research Motivation

Classical Tamil texts like **Tolkāppiyam** encode sophisticated linguistic structures, poetic landscapes (*Tiṇai*), phonology (*Eḻuttu*), morphology and syntax (*Col*), and sociolinguistic conventions (*Poruḷ*). Standard deep learning and pure LLM approaches frequently suffer from hallucinations, anachronistic interpretations, or lack of rigorous auditability.

This project implements a **Neuro-Symbolic hybrid reasoning architecture**:
- **Neural Layer**: Handles multilingual semantic retrieval (Tamil & English), query intent parsing, and rich natural language explanation generation via LLMs (OpenRouter / Nemotron / Gemma / OpenAI / Anthropic).
- **Symbolic Layer**: Uses a deterministic **Knowledge Graph** (Neo4j / NetworkX) and a **Nyāya logical validation engine** to construct formal proofs (*Pañcāvayava*), evaluate universal invariances (*Vyāpti*), and actively detect logical fallacies (*Hetvābhāsa*).

The result is an explainable, auditable, and epistemically grounded system capable of answering complex literary, grammatical, and poetics queries with verifiable textual grounding down to specific sūtras (*Cūttiram*).

---

## ✨ Key Features

- **5-Stage Nyāya Syllogism Generator**: Automatically produces formal *Pratijñā* (Hypothesis), *Hetu* (Reason), *Udāharaṇa* (Example & Invariable Concomitance), *Upanaya* (Application), and *Nigamana* (Conclusion) traces.
- **Defeasible Hetvābhāsa Guard**: Evaluates fallacies including *Savyabhicāra* (irregular reason), *Viruddha* (contradictory reason), *Satpratipakṣa* (counter-balanced claim), *Asiddha* (unproved premise), and *Bādhita* (sublated inference).
- **Interactive D3.js & Canvas Knowledge Graph**: Graph visualization supporting zoom/pan, node expansion, relationship inspection, and real-time synchronization with retrieved evidence.
- **Bilingual Querying & Benchmark Suite**: Seamlessly query in Tamil (e.g., அகத்திணை, புறத்திணை, மெய்ப்பாடு) or English with a built-in canonical 1000-query benchmark dataset.
- **Tiṇai Landscape & Poetics Explorer**: Deep structural breakdown of classical landscape conventions (*Mutaṟporuḷ*, *Karupporuḷ*, *Uripporuḷ*).
- **Real-Time Epistemic Metrics**: Continuous tracking of epistemic confidence scores, grounding percentages, and proof validation metrics.

---

## 🧠 Theoretical Framework: Nyāya Epistemology

### 1. Five-Stage Syllogism (Pañcāvayava)

Every answered query is converted into a formal inductive-deductive proof structure:

| Component | Sanskrit / Classical Term | Role in Reasoning Engine | Example from Tolkāppiyam |
| :--- | :--- | :--- | :--- |
| **Proposition** | *Pratijñā* (பிரதிஞ்ஞா) | The proposition / thesis to be established | *Mullai tiṇai represents the forest pastoral landscape of patient waiting.* |
| **Ground / Reason** | *Hetu* (ஹேது) | The causal evidence justifying the proposition | *Because its Uripporuḷ is Iruttal (patient waiting) situated in the forest tract.* |
| **Universal Example** | *Udāharaṇa* (உதாரணம்) | Empirical exemplar with invariable concomitance (*Vyāpti*) | *Wherever pastoral forest landscape is described, the sentiment is iruttal (e.g., Tol. Poruḷ 5).* |
| **Application** | *Upanaya* (உபநயம்) | Synthesis mapping the universal rule to the target query | *The query under review matches the criteria established in the Akattiṇai division.* |
| **Conclusion** | *Nigamana* (நிகமனம்) | Confirmed philosophical & textual conclusion | *Therefore, the classification of Mullai tiṇai is established and validated.* |

### 2. Fallacy Guard Engine (Hetvābhāsa Detection)

The reasoner runs rule-based and graph-based validation checks to flag non-sequiturs or unsupported claims:
- **Savyabhicāra (Erratic Reason)**: Reason exists where the target property does not.
- **Viruddha (Contradictory Reason)**: Reason disproves the thesis instead of supporting it.
- **Satpratipakṣa (Counter-balanced)**: An equally strong valid counter-argument or rule exists.
- **Asiddha (Unestablished Reason)**: The evidence is hypothetical or absent from the sūtra corpus.
- **Bādhita (Sublated Inference)**: Directly invalidated by canonical authoritative definitions (*Śabda*).

### 3. Epistemic Sources of Knowledge (Pramāṇas)

- **Pratyakṣa (Perception)**: Direct text-matching and verse citations.
- **Anumāna (Inference)**: Knowledge graph path traversal and *Vyāpti* relations.
- **Upamāna (Comparison / Analogy)**: Semantic vector similarity metrics.
- **Śabda (Verbal Testimony)**: Tolkāppiyar's canonical aphorisms and historical commentaries (Ilampuranar, Naccinarkkiniyar).

---

## 🏛 System Architecture

```mermaid
flowchart TD
    User([User / Scholar]) -->|Bilingual Query| UI[React 19 + Tailwind v4 UI]
    
    subgraph Frontend [Presentation & Visualization]
        UI --> QueryView[Query Center & Bilingual Library]
        UI --> D3Graph[Interactive D3 Knowledge Graph]
        UI --> ProofTrace[Nyāya 5-Stage Syllogism Card]
        UI --> Metrics[Epistemic Confidence & Fallacy Meters]
    end

    UI -->|REST API / JSON| API[Flask 3.0 REST Backend]

    subgraph Backend [Neuro-Symbolic Core Engine]
        API --> LangService[Language & Query Router]
        LangService --> RetrievalEngine[Hybrid Retrieval: BM25 + Dense Embeddings]
        LangService --> NyayaEngine[Nyāya Reasoner Engine]
        
        subgraph SymbolicLayer [Symbolic Knowledge Base]
            NyayaEngine --> KG[Neo4j Aura / NetworkX KG]
            NyayaEngine --> Vyapti[Vyāpti Rule & Premise Builder]
            NyayaEngine --> Hetvabhasa[Hetvābhāsa Defeasible Validator]
        end
        
        subgraph NeuralLayer [Neural Generative & Vector Layer]
            RetrievalEngine --> VectorStore[(Vector Embeddings / MiniLM)]
            NyayaEngine --> LLM[LLM Synthesis: OpenRouter / Nemotron / Gemma / OpenAI]
        end
    end

    SymbolicLayer --> ProofOutput[Audited Proof Trace & Grounded Citations]
    NeuralLayer --> ProofOutput
    ProofOutput --> API
```

---

## 🛠 Technology Stack

### Frontend
- **Framework**: React 19 (Hooks, Context API)
- **Bundler & Tooling**: Vite 8, ESLint
- **Styling**: Tailwind CSS v4, Lucide React icons
- **Visualizations**: D3.js (v7) for interactive force-directed graph physics, Recharts (v3) for analytics
- **Routing**: React Router DOM (v7)

### Backend
- **Framework**: Python 3.10+ / Flask 3.0+ with CORS middleware
- **Graph Database**: Neo4j (Official Python Driver v5.18+) & NetworkX for in-memory graph operations
- **Information Retrieval**: Rank-BM25 (lexical search) & Sentence-Transformers (`paraphrase-multilingual-MiniLM-L12-v2`)
- **Data Validation & Modeling**: Pydantic v2
- **Numeric & Scientific**: NumPy, Pandas, Scikit-learn, SciPy
- **LLM Integration**: OpenRouter API, OpenAI, Anthropic, Google Gemini (via HTTP/REST client)

### Testing & Automation
- **End-to-End Testing**: Playwright (v1.64+) with automated benchmark harness
- **Backend Testing**: Pytest
- **CI/CD**: GitHub Actions workflow (`playwright.yml`)

---

## 📁 Directory Structure

```text
├── .github/
│   └── workflows/
│       └── playwright.yml            # CI test runner pipeline
├── backend/
│   ├── api/
│   │   ├── routes/                   # Flask endpoints (query, corpus, kg, reasoning, etc.)
│   │   └── responses.py              # Standardized API response formatters
│   ├── config.py                     # Centralized environment configuration
│   ├── core/                         # Logging, custom exceptions, utilities
│   ├── database/                     # Neo4j connection pool and lifecycle manager
│   ├── data/                         # Canonical raw datasets, sūtra indexes, embeddings
│   ├── knowledge_graph/              # Graph builder, schema ontology, Neo4j queries
│   ├── llm/                          # LLM client abstractions (OpenRouter, Fallback handling)
│   ├── reasoning/                    # Core Nyāya reasoning engine
│   │   ├── nyaya_engine.py           # Orchestrates 5-stage inference
│   │   ├── premise_builder.py        # Extracts premises from graph nodes
│   │   ├── vyapti_identifier.py      # Universal concomitance evaluation
│   │   ├── validator.py              # Hetvābhāsa fallacy guard
│   │   └── confidence_evaluator.py   # Multi-factor epistemic confidence scoring
│   ├── retrieval/                    # BM25 and dense vector search
│   ├── tests/                        # Backend test suite (pytest)
│   ├── app.py                        # Flask application factory
│   └── requirements.txt              # Backend dependencies
├── public/                           # Static assets and icons
├── src/
│   ├── assets/                       # Image assets and illustrations
│   ├── components/
│   │   ├── common/                   # Reusable UI (D3 Knowledge Graph, Buttons, Badges)
│   │   ├── dashboard/                # Main reasoning views, Pancavayava cards, proof trace
│   │   │   └── overview/             # KPI grids, Tiṇai landscape explorer, Pramāṇa matrix
│   │   └── layout/                   # Header, Sidebar navigation
│   ├── context/
│   │   └── ReasonerContext.jsx       # Global application state management
│   ├── data/
│   │   └── canonical_1000_queries.json # 1,000 canonical benchmark queries
│   ├── services/                     # Frontend API clients, graph normalization, language utilities
│   ├── App.jsx                       # Main application shell
│   └── main.jsx                      # React 19 entrypoint
├── tests/                            # Playwright end-to-end integration tests
│   ├── data/tamil-queries.json       # Specialized Tamil test suite
│   ├── query-center.spec.js          # Core reasoning query tests
│   └── tamil-benchmark.spec.js       # Linguistic benchmark assertions
├── playwright.config.js              # Playwright test configuration
├── package.json                      # Frontend dependencies & scripts
├── vite.config.js                    # Vite bundler configuration
└── README.md                         # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

Ensure you have the following installed on your machine:
- **Node.js** (v18.0.0 or higher) and `npm`
- **Python** (v3.10 or higher) and `pip`
- (Optional but recommended) Access to a **Neo4j** instance (local or Neo4j Aura cloud)

---

### Backend Setup (Python / Flask)

1. **Navigate to the backend directory**:
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment**:
   - On Windows (PowerShell):
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - On Linux/macOS:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   Create a `.env` file in `backend/.env` (or configure system variables):
   ```env
   FLASK_ENV=development
   FLASK_DEBUG=True
   PORT=5000
   CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
   
   # Optional: LLM Generation API (e.g., OpenRouter)
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   OPENROUTER_MODEL=nvidia/nemotron-3-super-120b-a12b:free
   
   # Optional: Neo4j Aura / Local Instance
   NEO4J_URI=neo4j+s://your-instance.databases.neo4j.io
   NEO4J_USERNAME=neo4j
   NEO4J_PASSWORD=your_neo4j_password
   ```

5. **Start the backend server**:
   ```bash
   python app.py
   ```
   *The API will be live at `http://127.0.0.1:5000`.*

---

### Frontend Setup (React / Vite)

1. **Navigate to the root directory**:
   ```bash
   cd ..
   ```

2. **Install Node packages**:
   ```bash
   npm install
   ```

3. **Configure Frontend Environment Variables**:
   Create a `.env` file in the root directory:
   ```env
   VITE_API_BASE_URL=http://127.0.0.1:5000
   ```

4. **Launch the Vite Development Server**:
   ```bash
   npm run dev
   ```
   *The application will be accessible at `http://localhost:5173`.*

---

## ⚙️ Environment Configuration

| Variable | Scope | Description | Default |
| :--- | :--- | :--- | :--- |
| `VITE_API_BASE_URL` | Frontend | Target URL for Flask backend endpoints | `http://127.0.0.1:5000` |
| `PORT` | Backend | Port for Flask web server | `5000` |
| `FLASK_ENV` | Backend | Application mode (`development` / `production`) | `development` |
| `CORS_ORIGINS` | Backend | Permitted origins for Cross-Origin Resource Sharing | `http://localhost:5173,...` |
| `CORPUS_NAME` | Backend | Primary canonical corpus | `Tolkāppiyam` |
| `MIN_CONFIDENCE_THRESHOLD` | Backend | Epistemic confidence cutoff for verified reasoning | `0.75` |
| `MAX_HETVABHASA_TOLERANCE` | Backend | Fallacy tolerance threshold before proof rejection | `0.05` |
| `EMBEDDING_MODEL_NAME` | Backend | HuggingFace model for semantic retrieval | `paraphrase-multilingual-MiniLM-L12-v2` |
| `OPENROUTER_API_KEY` | Backend | API Key for OpenRouter LLM inference | (Optional) |
| `NEO4J_URI` | Backend | Neo4j Bolt/Aura connection URI | (Optional) |

---

## 📡 API Reference

The backend exposes a structured RESTful API under `/api/`:

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Comprehensive health check (backend, indexed sūtras, Neo4j, reasoner status) |
| `GET` | `/api/health/neo4j` | Specific connection status of the Neo4j Knowledge Graph store |
| `POST` | `/api/query` | Primary reasoning entry point. Accepts a user query, executes retrieval, graph extraction, Nyāya syllogism synthesis, and fallacy guarding |
| `GET` | `/api/corpus/sutras` | Paginated retrieval and inspection of canonical Tolkāppiyam sūtras |
| `GET` | `/api/kg/subgraph` | Fetches subgraphs based on focal concepts, entities, or *Tiṇai* relations |
| `POST` | `/api/reasoning/validate` | Directly validates an input inference against the *Hetvābhāsa* rule-set |
| `GET` | `/api/analytics/summary` | Global summary of epistemic metrics, query distribution, and corpus coverage |

---

## 🧪 Testing & Quality Assurance

### End-to-End Testing (Playwright)
The project includes a Playwright test suite for validating query resolution, UI components, and bilingual Tamil rendering:

```bash
# Run all Playwright tests headlessly
npx playwright test

# Run tests with interactive UI mode
npx playwright test --ui

# Run specifically the Tamil benchmark suite
npx playwright test tests/tamil-benchmark.spec.js
```

### Backend Unit & Integration Tests (Pytest)
```bash
cd backend
pytest
```

---

## 📄 License & Academic Attribution

This project was developed as part of an advanced research and engineering initiative exploring **computational Indian epistemology** and **classical Tamil digital humanities**.

If using this codebase or framework in academic work, please cite:
> **Nyāya Neuro-Symbolic Reasoner for Classical Tamil Literature (Tolkāppiyam)**  
> *A hybrid architecture combining Pañcāvayava syllogistic inference, Hetvābhāsa fallacy validation, and multilingual knowledge graphs.*
