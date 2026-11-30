# Lab 06 – Building a Tool-Using AI Agent with Ollama

## Overview
This practical focuses on developing tool-using AI agents using Python and Ollama.

## Practical Tasks

- Part A – Basic AI Agent with Tools
- Part B – AI Agent with Memory
- Part C – AI Agent with RAG
- Part D – AI Agent with Google Calendar
- Part E – AI Agent Workflow using n8n and Ollama

## Project Structure

- notebooks/ – Python implementation files
- screenshots/ – Practical implementation screenshots

## Technologies Used

- Python
- Ollama
- LangChain
- ChromaDB
- Google Calendar API
- n8n

---

## Part A – Basic AI Agent with Tools

Developed a Python-based AI agent using Ollama and LangChain with six tools.

**Implemented Tools:**

1. Calculator – performs mathematical calculations.
2. Date and Time – retrieves the current date and time.
3. Notepad – opens Notepad and writes user-provided text.
4. File Search – searches for files in a specified directory.
5. File Creation – creates text files with user-provided content.
6. System Information – retrieves operating system, processor and memory information.

**Testing:** All six tools were tested successfully.

## Part B – AI Agent with Memory

Developed an AI agent with persistent memory using SQLite.

**Implemented Features:**

- Saves user information in an SQLite database.
- Retrieves previously stored information using the memory search tool.
- Performs calculations using the calculator tool.
- Retains stored information after restarting the agent.

**Testing:**

- Successfully saved user information.
- Retrieved previously saved information.
- Tested calculator functionality.
- Verified memory persistence after restarting the agent.

## Evidence – Screenshots

The screenshots folder contains evidence of the practical implementation and testing of Parts A and B.

## Part C – AI Agent with RAG

### Overview
This part focuses on integrating a Retrieval-Augmented Generation (RAG) system into an AI agent. The agent retrieves relevant information from a university knowledge base and uses it to answer user questions.

### Tools Implemented
- RAG Search – Retrieves relevant information from PDF documents.
- Calculator – Performs mathematical calculations.
- Memory Search – Retrieves previously stored user information.

### Technologies Used
- Python
- Ollama (Llama 3.2:3B)
- LangChain
- ChromaDB
- BM25 Retriever
- PDF document processing

### Testing
- Successfully launched the RAG AI Agent.
- Tested the RAG Search tool using an NSBM attendance question.
- Tested the Calculator tool with `125 * 8`, which returned `1000`.
- Tested the Memory Search tool, which retrieved the stored user name.

### Screenshots
- `rag_agent_start.png` – RAG Agent startup.
- `rag_search_test.png` – RAG Search test.
- `rag_calculator_test.png` – Calculator test.
- `rag_memory_test.png` – Memory Search test.

### Observation
The RAG system processed 35 pages and created 54 text chunks. However, it could not find the attendance requirement in the available documents. This demonstrates the importance of using relevant and reliable knowledge sources.
