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
