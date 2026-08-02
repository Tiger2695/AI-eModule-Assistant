# AI eModule Assistant Architecture

Version: v1.0.0

Project ID: APE-001

Status: Stable

---

# 1. Objective

AI eModule Assistant is the first project in the AI Product Engineering Learning Series.

The objective is not to build the most feature-rich AI application.

The objective is to understand how production-style AI systems are architected by building a simple, modular, and extensible application that can evolve over multiple versions.

---

# 2. Problem Statement

Educational PDF documents are often static and difficult to explore.

The goal of Version 1 is to build a system capable of:

- Uploading an educational PDF
- Parsing complex layouts into structured Markdown
- Generating AI-powered summaries
- Extracting key points
- Answering questions using only the document context

while keeping the architecture clean and easy to extend.

---

# 3. System Architecture

```
                    User
                      │
                      ▼
              Streamlit Interface
                      │
                      ▼
                  app.py
          (Application Controller)
                      │
        ┌─────────────┴─────────────┐
        ▼                           ▼
   parser.py                   chains.py
        │                           │
        ▼                           ▼
   LlamaParse                 prompts.py
        │                           │
        ▼                           ▼
 Parsed Markdown              llm.py
        │                           │
        └─────────────┬─────────────┘
                      ▼
               Google Gemini
                      │
                      ▼
                  Response
```

---

# 4. Data Flow

```
User

↓

Upload PDF

↓

app.py

↓

utils.py
(Save Uploaded File)

↓

parser.py

↓

LlamaParse

↓

Markdown

↓

utils.py
(Cache Markdown)

↓

chains.py

↓

prompts.py

↓

llm.py

↓

Google Gemini

↓

Response

↓

Streamlit UI

↓

User
```

---

# 5. Project Structure

```
ai_emodule_assistant/

├── app.py
├── config.py
├── Dockerfile
├── requirements.txt
├── README.md
├── ARCHITECTURE.md

├── uploads/
├── parsed_output/

└── src/
    ├── parser.py
    ├── llm.py
    ├── prompts.py
    ├── chains.py
    ├── utils.py
    └── ui.py
```

---

# 6. Module Responsibilities

| Module     | Responsibility                              |
| ---------- | ------------------------------------------- |
| app.py     | Controls the complete application workflow  |
| ui.py      | Streamlit user interface                    |
| parser.py  | Converts PDF into Markdown using LlamaParse |
| prompts.py | Stores all prompt templates                 |
| llm.py     | Creates the Gemini LLM instance             |
| chains.py  | Executes LangChain workflows                |
| utils.py   | File handling and local caching             |
| config.py  | Loads application configuration             |

---

# 7. Technology Decisions

## Streamlit

Purpose

Rapid development of internal AI applications.

Why?

- Fast development
- Simple deployment
- Excellent for MVPs

Not chosen for

- Large-scale enterprise frontend applications

---

## LlamaParse

Purpose

Convert educational PDFs into structured Markdown.

Why?

Educational documents often contain:

- Tables
- Images
- Multi-column layouts
- Complex formatting

Traditional PDF parsers struggle with these.

---

## LangChain

Purpose

Orchestrate Prompt → LLM → Output workflow.

Why?

Provides modular AI pipelines and makes future upgrades easier.

Version 1 intentionally uses only the required LangChain features.

---

## Google Gemini

Purpose

Generate AI responses.

Why?

- Fast
- Good reasoning
- Easy API integration

---

## Docker

Purpose

Containerize the application for reproducible deployment.

Status

Planned for Version 1 Release.

---

# 8. Engineering Decisions

## Included

- Modular architecture
- Prompt separation
- LLM abstraction
- Parser abstraction
- Local Markdown cache
- Clean folder structure

---

## Deferred Features

The following features are intentionally excluded from Version 1.

- Retrieval Augmented Generation (RAG)
- Embeddings
- Vector Database
- Agents
- LangGraph
- Authentication
- Database
- Chat History
- Multi-user support

Reason:

The goal of Version 1 is to master the core AI pipeline before introducing additional complexity.

---

# 9. Future Roadmap

## Version 1

Simple AI Document Assistant

Status

Completed

---

## Version 2

Objective

Transform the assistant into a Retrieval-Augmented Generation (RAG) system.

Planned Features

- Chunking
- Embeddings
- Vector Database
- Semantic Retrieval

---

## Version 3

Objective

Support multiple educational documents.

Planned Features

- Knowledge Base
- Metadata
- Multi-document search

---

## Version 4

Objective

AI-assisted educational content creation.

Planned Features

- eModule Generator
- Quiz Generation
- Flashcards
- Interactive Learning Content

---

## Version 5

Objective

Enterprise AI Learning Platform.

Planned Features

- Authentication
- User Projects
- Chat History
- AI Agents
- Tool Calling
- Content Management

---

# 10. Engineering Philosophy

This project follows a simple engineering principle:

> Build the simplest working solution first.
> Add complexity only when it solves a real problem.

The architecture is intentionally modular so that every future version extends the existing system instead of replacing it.

Working Software > Over Engineering

---

# 11. Intended Use

This repository is part of the AI Product Engineering Learning Series.

It is designed as a reference architecture for learning production-style AI engineering concepts using publicly available educational content.

Future enterprise implementations should be developed separately according to organizational requirements and policies.

---

# 12. Version History

| Version | Status    | Description                              |
| ------- | --------- | ---------------------------------------- |
| v1.0.0  | ✅ Stable | PDF Parsing + Summary + Key Points + Q&A |
| v2.0    | Planned   | RAG Integration                          |
| v3.0    | Planned   | Knowledge Base                           |
| v4.0    | Planned   | AI Content Generation                    |
| v5.0    | Planned   | Enterprise Learning Platform             |

---

© 2026 Chitransh Mankar

AI Product Engineering Learning Series
