# AI eModule Assistant

AI eModule Assistant is a modular AI application that parses educational PDF documents using LlamaParse and generates AI-powered summaries, key points, and contextual question answering using LangChain and Google Gemini.

This project was built as part of the **AI Product Engineering Learning Series** to understand production-style architecture, modular design, and engineering decisions rather than simply using AI frameworks.

---

## Purpose

This repository is part of the AI Product Engineering Learning Series.

The project demonstrates architectural decisions, modular design and iterative product development using publicly available educational content.

It is intended as a learning reference for AI engineering concepts.

---

## Project Information

| Item       | Value            |
| ---------- | ---------------- |
| Project ID | APE-001          |
| Version    | v1.0.0           |
| Status     | Stable           |
| Developer  | Chitransh Mankar |

---

## Features

- PDF Upload
- LlamaParse Integration
- Markdown Extraction
- AI Summary Generation
- Key Points Extraction
- Contextual Question Answering
- Local Markdown Caching
- Modular Architecture
- Docker Ready

---

## Tech Stack

| Layer             | Technology              |
| ----------------- | ----------------------- |
| Frontend          | Streamlit               |
| Document Parsing  | LlamaParse              |
| LLM Orchestration | LangChain (LCEL)        |
| LLM               | Google Gemini 2.5 Flash |
| Language          | Python                  |
| Deployment        | Docker                  |

---

## Architecture

```
User
   │
   ▼
Streamlit UI
   │
   ▼
LlamaParse
   │
   ▼
Parsed Markdown
   │
   ▼
LangChain
   │
   ▼
Google Gemini
   │
   ▼
Response
```

---

## Project Structure

```text
ai_emodule_assistant/

├── app.py
├── config.py
├── Dockerfile
├── README.md
├── ARCHITECTURE.md
├── requirements.txt
│
├── uploads/
├── parsed_output/
│
└── src/
    ├── parser.py
    ├── llm.py
    ├── prompts.py
    ├── chains.py
    ├── utils.py
    └── ui.py
```

---

## How It Works

1. Upload an NCERT eModule PDF.
2. The PDF is parsed using LlamaParse.
3. Parsed Markdown is cached locally.
4. LangChain builds the AI pipeline.
5. Gemini generates:
   - Summary
   - Key Points
   - Question Answering
6. Results are displayed in the Streamlit interface.

---

## Learning Objectives

This project focuses on understanding:

- Docker
- LlamaParse
- LangChain
- Prompt Engineering
- Modular AI Architecture
- Production-style Folder Structure
- Engineering Trade-offs

---

## Future Roadmap

### Version 2

- Embeddings
- Vector Database
- Retrieval Augmented Generation (RAG)

### Version 3

- Multiple Document Support
- Document Library

### Version 4

- Authentication
- Chat History

### Version 5

- AI Agents
- Tool Calling

---

## Engineering Philosophy

This project follows a simple principle:

> Build the simplest working version first.
> Scale only when the problem demands it.

The architecture is intentionally modular so future versions can evolve without major rewrites.

---

## License

This project is developed as part of the AI Product Engineering Learning Series.

The goal is to understand production-grade AI architecture by evolving a simple working prototype into a scalable educational AI platform.

© 2026 Chitransh Mankar
