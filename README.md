# 🧠 Nexus Command — AI Process Intelligence, Consulting CRM & Automation Governance

> **Architecture Case Study & Portfolio Showcase**  
> **Author:** **Alejandro Sanchez Ramirez** *(AI Agents & Automations — WBS Coding School)*  
> **Status:** Production v4.5 · Neuro-Symbolic AI Consulting OS for Automation Agencies · **All Rights Reserved**

---

> [!IMPORTANT]
> **Proprietary Source Code Notice:**  
> To protect intellectual property, the full production source code (`FastAPI` deterministic engines, 4-layer `PII Firewall`, `React 19` studio, and `PostgreSQL + pgvector` migrations) is hosted in a **private repository**.  
> This public repository provides the **System Architecture Case Study**, **Live Platform Screenshots**, **OpenAPI 3.1 Contract** ([`samples/openapi-contract.json`](./samples/openapi-contract.json)), **CI AST Security Guard Sample** ([`samples/test_ast_pii_firewall_guard.py`](./samples/test_ast_pii_firewall_guard.py)), and a **[🌐 Live Rendered Interactive Web Preview (Click to Open)](https://htmlpreview.github.io/?https://github.com/ASRtech-dev/nexus-command-showcase/blob/main/index.html)** *(or via [GitHub Pages](https://asrtech-dev.github.io/nexus-command-showcase/) · [HTML source](./index.html))*.

> [!NOTE]
> **🛡️ Synthetic Demo Data Disclaimer / Aviso de Datos Sintéticos:**  
> **EN:** All company names (*FerreMax Distribución PyME*, *Consultoría Vértice PyME*, *TransNorte Logística PyME*), stakeholder contacts, tax IDs (DNI/CIF), IBANs, financial metrics, and business processes shown in the screenshots and documentation are **100% synthetic, fictitious seed data** created exclusively for technical demonstration purposes. **No real company, client, or confidential business process data is displayed.**  
> **ES:** Todos los nombres de empresas, contactos, NIF/CIF, cuentas IBAN, métricas financieras y procesos de negocio que aparecen en las capturas de pantalla y en la documentación son **datos sintéticos 100% ficticios** generados exclusivamente para demostración técnica. **No pertenece ni expone datos de ninguna empresa o proceso real.**

---

## 📸 Live Application Screenshots (v4.0)

### 1. Command Center — Global OPI-T (0–100), 7 Live Circuit Breakers & RAG AI Copilot
![Command Center](./screenshots/01-command-center.png)

### 2. SME Clients & Process Intelligence CRM — Multi-Tenant Accounts, PII Blocklists & NetworkX Diagnostics
![SME Clients & Processes](./screenshots/02-sme-clients-crm.png)

### 3. AI Process Studio — Left-to-Right Interactive Process Map (`🔥 TOC` Bottleneck & 6-Tier Automation Colors)
![Left-to-Right Process Flow Map](./screenshots/03-process-flow-map-lr.png)

### 4. Deterministic 17 Lean Six Sigma Methodologies, OPI-P Score & 3-Year NPV ROI Engine
![17 Methodologies & 3Y NPV ROI](./screenshots/04-17-methodologies-roi-npv.png)

### 5. Left-to-Right Architecture Dependency Map & Transitive Blast Radius Simulator
![Architecture Map LR](./screenshots/05-architecture-map-lr.png)

### 6. SOP 04 Append-Only SHA-256 Cryptographically Sealed Executive Reports & WeasyPrint PDF
![Sealed SHA-256 Reports](./screenshots/06-sealed-sha256-reports.png)

---

## 🌍 1. Executive Summary (EN)

**Nexus Command** is the **AI Consulting & Automation Operating System for Boutique Agencies and Consultants serving SMEs**. It compresses 3 weeks of unbillable discovery, Miro mapping, and fragile Excel ROI modeling into a repeatable **5-minute, GDPR-safe session** that solves the 3 biggest failures in SME automation:
1. **The Privacy Wall (RGPD/GDPR):** SMEs refuse to paste invoices, DNI/CIF, IBANs, or client calls into ChatGPT → **Live 3-Pane 4-Layer Local PII Firewall + Fernet Vault + Zero-PII Egress Audit Ledger**.
2. **Automating Chaos & Hallucinated ROI:** Freelancers bolt bots onto broken processes → **Deterministic Python Engine ("Lean First" 6-Tier Matrix + 17 Lean Six Sigma Methodologies + CFO Sensitivity + 3-Year NPV)**.
3. **Ungoverned Bots & "Where is the AI Agent?":** → **Global Agentic AI Copilot** (visible tool trace + Human-in-the-Loop approval) + **6 Connected Local `n8n` Workflows (`WF-A1`..`WF-F1`)**, including **`WF-D1` (LangChain AI Agent with Memory + 3 FastAPI Tools behind the Local PII Firewall)** and **7 Live Circuit Breakers**.

### Core Architectural Principle: Neuro-Symbolic Separation
- **Generative AI (`Gemini 2.5 Flash`)** is used *strictly* for unstructured extraction and To-Be process drafting—and **only** after passing through a **4-Layer Local PII Firewall** with reversible Fernet AES-128-CBC vaulting.
- **100% of business math is deterministic Python:** DAG critical-path analysis (`NetworkX`), **17 Lean Six Sigma & Process Engineering methodologies**, **6-Tier ROI + 3-Year NPV**, **7 live Circuit Breakers**, and **SHA-256 cryptographically sealed PDF reports (`WeasyPrint` + PostgreSQL append-only triggers)**.

---

## 🏗️ 2. System Architecture Diagram

```mermaid
flowchart LR
    UI["Frontend: React 19 + TypeScript 5.9<br/>Vite 7 · TanStack Query · Zustand<br/>React Flow LR · Recharts · i18next (EN/ES)"]
    API["Backend: Python 3.12 + FastAPI<br/>Pydantic v2 · SQLAlchemy 2.0 Async · Argon2id JWT"]
    PII["4-Layer Local PII Firewall<br/>1. Client Blocklist<br/>2. ES/MX/DE/EU Checksums (DNI/CIF/IBAN/Luhn)<br/>3. phonenumbers · 4. Offline spaCy NER (es/en/de)<br/>Fernet Vault + EgressGuard + CI AST Guard"]
    ENG["Deterministic Python Engines<br/>NetworkX DAG & Blast Radius<br/>17 Lean Six Sigma Methodologies + OPI-P<br/>6-Tier ROI & 3-Year NPV<br/>Compilers: Nexus DTOs / n8n / BPMN 2.0 XML"]
    DB["PostgreSQL 16 + pgvector<br/>HNSW Vector RAG vector(256)<br/>SOP 04 Append-Only Triggers"]
    N8N["Local n8n Orchestrator (:5679)<br/>WF-A1 · WF-B1 · WF-C1 · WF-E1<br/>HMAC-SHA256 Signed Webhooks"]
    GEM["Gemini 2.5 Flash API<br/>Receives 0% Raw PII"]

    UI <-->|"Typed OpenAPI REST"| API
    API --> ENG
    API --> PII
    PII -->|"Redacted Tokens Only ([PERSON_1], [IBAN_1])"| GEM
    API <-->|"asyncpg + HNSW <=>"| DB
    API <-->|"HMAC X-Nexus-Signature"| N8N
```

---

## 🧩 3. Platform Modules (SME 5-Step Mode & 12-Module Full Suite)

- **🎯 SME Consulting Mode (5 Steps)** vs **🛠️ Full Governance Suite (12 Modules)** toggle in the sidebar:
  1. **Command Center (`/`):** Global **OPI-T (0–100)** health score, 5-axis Radar, live **7 Circuit Breakers** banner, and **RAG AI Copilot** with 1-click prompt chips.
  2. **SME Clients & Process CRM (`/clients`):** Multi-tenant SME accounts, stakeholder mapping, custom PII blocklists, and `NetworkX` critical-path diagnostics.
  3. **AI Process Studio (`/studio`):**
     - **Tab 1 — Multimodal Discovery & RAG:** Audio (`faster-whisper` local), PDF, DOCX, CSV, JSON, and EML ingestion → 4-layer PII redaction → `pgvector` HNSW indexing.
     - **Tab 2 — 17 Methodologies & 3Y NPV ROI:** Interactive Left-to-Right (`LR`) process map with `🔥 TOC` bottleneck highlighting, OPI-P (0–100), and 1-click bridges to Initiatives & Sealed PDF.
     - **Tab 3 — To-Be Generator & Compilers:** Prunes NVA steps, splices DAG edges transitively, and compiles **BPMN 2.0 XML (`BPMNDI`)**, **Mermaid Swimlanes**, **n8n Draft JSON (`active: false`)**, and **Architecture/Risk/ADR DTOs**.
     - **Tab 4 — Local n8n & 7 Circuit Breakers:** Manages the 4 core `n8n` workflows (`WF-A1`, `WF-B1`, `WF-C1`, `WF-E1`) and live telemetry health.
  4. **Architecture Map (`/architecture`) & ADRs (`/adr`):** Interactive Left-to-Right (`LR`) dependency graph with transitive **Blast Radius** simulator and deterministic impact summaries.
  5. **Roadmaps (`/roadmap`) & Initiatives (`/initiatives`):** Gantt timeline, conflict detector, atomic **What-If Scenario Simulator**, and mandatory `validation_url` evidence gate.
  6. **Risk Intelligence (`/risks`), Health Metrics (`/metrics`), Release Gates (`/releases`) & Comms (`/communication`):** 5×5 PFMEA heatmap (`P × I × D`), CTQ time-series charts, hard `NO-GO` release blocker, and audience templates.
  7. **SOP 04 Sealed Executive Reports (`/reports`):** Append-only PostgreSQL ledger (DB triggers block `UPDATE`/`DELETE`), **SHA-256** integrity verification, compensation amendments, and **WeasyPrint A4 PDF** export.

---

## 🛡️ 4. Zero Cloud PII Exposure — 4-Layer Local Firewall

```mermaid
sequenceDiagram
    participant C as Consultant / n8n WF-A1
    participant F as FastAPI Ingestion & 4-Layer PII Engine
    participant V as Encrypted Fernet Vault (PostgreSQL)
    participant G as Independent EgressGuard
    participant L as Gemini 2.5 Flash

    C->>F: Upload Audio / PDF / Interview (Contains Names, DNI, IBAN, Emails)
    F->>F: Layer 1 (Client Blocklist) + Layer 2 (Checksums) + Layer 3 (Phones) + Layer 4 (spaCy NER)
    F->>V: Store AES-128-CBC + HMAC Encrypted Token Map ([PERSON_1], [IBAN_1])
    F->>G: Secondary Zero-NLP Regex/Checksum Scan
    G->>L: Send 100% Redacted Prompt
    L-->>F: Structured JSON with Redacted Placeholders
    F->>V: Local Rehydration for Authorized Consultant View
```

---

## 📐 5. The 17 Deterministic Methodologies Engine

| # | Methodology | Family | Output Computed Deterministically in Python |
| :-: | :--- | :--- | :--- |
| 1 | **SIPOC** | Lean | Suppliers, Inputs, Process boundaries, Outputs, Customers |
| 2 | **8 Wastes (TIMWOODS)** | Lean | Non-Value-Add wait, rework, handoff & over-processing waste |
| 3 | **Value Stream Mapping (VSM)** | Lean | Critical-path Lead Time, Process Cycle Efficiency (`PCE%`) & Little's Law WIP |
| 4 | **Takt Time & Yamazumi** | Lean | Available capacity vs. customer demand & human operator load balance |
| 5 | **DPMO, Sigma Level & COPQ** | Six Sigma | Rolled Throughput Yield (`RTY`), Sigma capability & annual Cost of Poor Quality |
| 6 | **CTQ Tree** | Six Sigma | Critical-to-Quality thresholds for cycle time, yield, and SLA |
| 7 | **PFMEA** | Six Sigma | Failure Mode RPN (`Probability × Impact × Detectability`) |
| 8 | **Theory of Constraints (TOC)** | Flow | Primary bottleneck identification + 5 Focusing Steps |
| 9 | **5 Whys** | Root Cause | Causal chain anchored on the primary bottleneck step |
| 10 | **Ishikawa (6M + 2P)** | Root Cause | Fishbone categorization across Method, Machine, People, Measurement |
| 11 | **Pareto 80/20** | Prioritization | Cumulative delay & rework concentration ranking |
| 12 | **BPMN 2.0 Structural Validation** | Architecture | Gateways, swimlane handoffs, and `<bpmndi:BPMNDiagram>` coordinates |
| 13 | **Kaizen / PDCA + Poka-Yoke** | Continuous Imp. | Mistake-proofing controls before automation |
| 14 | **BPR Hard Guard** | Reengineering | Blocks premature automation when `PCE < 10%` and `RTY < 50%` |
| 15 | **Service Blueprinting** | CX / Ops | Frontstage vs. backstage vs. support line of visibility |
| 16 | **Process Mining Lite** | Telemetry | Conformance & cycle drift against target SLA |
| 17 | **7-Dimension Automation Matrix** | AI Governance | Scores `D1..D7` rubrics into 6 automation tiers + **3-Year NPV (`10%`)** |

---

## 🇪🇸 6. Resumen en Español (Caso de Estudio y Marca Personal)

**Nexus Command** es una plataforma de consultoría de procesos con IA, CRM para PyMEs y gobernanza de automatizaciones (`n8n`) desarrollada por **Alejandro Sanchez Ramirez**.
- **Privacidad Total:** Ningún dato personal o financiero de clientes sale hacia el LLM gracias al **Firewall PII Local de 4 capas** validado mediante pruebas de análisis estático AST ([`samples/test_ast_pii_firewall_guard.py`](./samples/test_ast_pii_firewall_guard.py)).
- **Rigor Matemático:** Combina **React 19 + TypeScript** con un backend **Python 3.12 + FastAPI + PostgreSQL 16 (`pgvector`) + NetworkX + WeasyPrint** verificados con **29 tests de backend (`pytest`)**, **28 tests de frontend (`Vitest`)** y **8 bloques E2E de pila completa**.

---

## 📫 Contact & Attribution

- **Author:** Alejandro Sanchez Ramirez
- **Program:** WBS Coding School — *AI Agents & Automations*
- **License:** Copyright © 2026 Alejandro Sanchez Ramirez — **All Rights Reserved** ([`LICENSE`](./LICENSE))
