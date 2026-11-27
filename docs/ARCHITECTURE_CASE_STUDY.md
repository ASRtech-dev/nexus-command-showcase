# Nexus Command — Technical Architecture & Stakeholder Case Study

> **Author:** Alejandro Sanchez Ramirez  
> **Version:** v4.0 · Neuro-Symbolic AI Process Intelligence & Governance Platform

---

## 1. Why Neuro-Symbolic AI for Process Consulting?

Pure LLM wrappers fail in enterprise consulting because LLMs hallucinate financial numbers and expose confidential client data. **Nexus Command** enforces a strict architectural boundary:

1. **Deterministic Graph & Financial Layer (Python 3.12):**
   - `NetworkX` computes DAG validation, rework cycles, critical path lead time, betweenness centrality (Single Points of Failure), and transitive Blast Radius.
   - The **17-Methodology Engine** and **6-Tier ROI Engine** compute Process Cycle Efficiency (`PCE`), Rolled Throughput Yield (`RTY`), Cost of Poor Quality (`COPQ`), 15% maintenance OPEX, and **3-Year Discounted NPV (10% discount rate)**.
2. **4-Layer Local PII Firewall:**
   - Every document (audio transcribed locally via `faster-whisper`, PDF, DOCX, CSV, JSON, EML) is scrubbed locally using Client Blocklists, mathematical checksum validators (Spanish DNI/NIE/CIF, Mexican RFC/CURP, German Steuer-ID, IBAN MOD-97, Luhn credit cards), `phonenumbers`, and offline multilingual `spaCy` models (`es`, `en`, `de`).
   - Reversible token mappings live only in local PostgreSQL encrypted with **Fernet (AES-128-CBC + HMAC-SHA256)**.
3. **Immutable Governance (SOP 04):**
   - Executive reports are sealed with canonical **SHA-256** hashes and protected by PostgreSQL `BEFORE UPDATE OR DELETE` triggers.
   - Any modification requires an append-only compensation record linked to the previous hash, exported as an A4 forensic PDF via **WeasyPrint**.

---

## 2. Local n8n Automation Loops (4 Core Workflows)

- **`WF-A1` — Multimodal Discovery Inbox:** Watches `/data/intake` → triggers local PII redaction & `pgvector` HNSW indexing → logs telemetry.
- **`WF-B1` — Telemetry & 7 Circuit Breakers Feeder:** Polls system health every 15 minutes (plus `Error Trigger`) → evaluates the 7 Circuit Breakers (`deadlock`, `risk_overload`, `legal_block`, `blind_flight`, `compliance_breach`, `low_adoption`, `resource_burnout`) → escalates critical alerts.
- **`WF-C1` — War-Room Executive Dispatcher:** Receives HMAC-signed alerts → formats executive notification → records `delivered` callback in the SOP 04 audit ledger.
- **`WF-E1` — Process Factory Loop:** Compiles optimized To-Be process graphs into allowlisted `n8n` draft workflows (`active: false` by default until Go/No-Go Release Gate approval).

---

## 3. Quality Engineering & Verification Metrics

- **Backend Verification:** `ruff` (0 lint errors) + `pytest` (**29/29 unit & integration tests**, including AST import guard and PII leak injection tests).
- **Frontend Verification:** TypeScript 5.9 strict mode (`0` errors) + ESLint (`0` errors) + Vitest (**14/14 test suites, 28/28 tests**).
- **Full-Stack E2E Suite:** **8/8 live automated checks** across FastAPI, PostgreSQL 16, `pgvector` HNSW, 17 methodologies, BPMN 2.0 XML + `BPMNDI`, `n8n` compiler, and SHA-256 WeasyPrint PDF generation.
