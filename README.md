# AIOps Network Log Analyzer (Huawei VRP)

A privacy-first AIOps microservice that parses raw network incident logs and generates structured root-cause analysis and vendor-specific **Huawei VRP** remediation commands using a locally hosted LLM.

## Why This Architecture?
Enterprise network logs contain sensitive topology, IP addressing, and security data that cannot be sent to external cloud LLM APIs. This service solves that by combining:
- **Air-Gapped Local Inference:** Powered by **Ollama (`qwen2.5:7b`)** so logs never leave local infrastructure.
- **Strict Structured Output:** Uses **Pydantic** schemas to enforce predictable JSON responses instead of free-form text.
- **Production-Ready API Layer:** Built with **FastAPI** and **Uvicorn**, exposing interactive Swagger UI documentation out of the box.

## Tech Stack
- **Backend & API:** Python, FastAPI, Uvicorn
- **Schema Validation:** Pydantic v2
- **Local LLM Inference:** Ollama (`qwen2.5:7b`)
- **Target Domain:** Huawei Datacom / VRP Enterprise Networking

## Project Structure
```text
aiops_analyzer/
├── main.py            # FastAPI application and endpoints
├── analyzer.py        # Ollama LLM client and prompt logic
├── schemas.py         # Pydantic request/response schemas
├── requirements.txt   # Pinned Python dependencies
└── .gitignore         # Excludes local venv and cache files
```
## Quickstart

### 1. Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com/) installed locally

### 2. Pull the local LLM
```bash
ollama pull qwen2.5:7b
