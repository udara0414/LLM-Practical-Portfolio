
# Lab 06 – Building a Tool-Using AI Agent with Ollama

## Overview

This practical focuses on developing tool-using AI agents using Python and Ollama. It explores how AI agents can interact with external tools, store information using memory, retrieve information from documents, and automate tasks through external services.

## Practical Tasks

- Part A – Basic AI Agent with Tools
- Part B – AI Agent with Memory
- Part C – AI Agent with RAG
- Part D – AI Agent with Google Calendar
- Part E – AI Agent Workflow using n8n and Ollama

## Project Structure

```text
Lab-06-AI-Agents/
│
├── notebooks/
│   └── Python implementation files
│
├── screenshots/
│   └── Practical implementation screenshots
│
└── README.md
```

## Technologies Used

- Python
- Ollama
- LangChain
- ChromaDB
- SQLite
- Google Calendar API
- n8n
- Docker

---

## Part A – Basic AI Agent with Tools

### Overview

Developed a Python-based AI agent using Ollama and LangChain with six tools.

### Implemented Tools

1. Calculator – Performs mathematical calculations.
2. Date and Time – Retrieves the current date and time.
3. Notepad – Opens Notepad and writes user-provided text.
4. File Search – Searches for files in a specified directory.
5. File Creation – Creates text files with user-provided content.
6. System Information – Retrieves operating system, processor and memory information.

### Testing

All six tools were tested successfully.

### Screenshots

- `calculator_test.png.png` – Calculator tool testing.
- `datetime_test.png.png` – Date and time tool testing.
- `notepad_test.png.png` – Notepad tool testing.
- `file_search_test.png.png` – File search tool testing.
- `file_creation_test.png.png` – File creation tool testing.
- `system_information_test.png.png` – System information tool testing.

---

## Part B – AI Agent with Memory

### Overview

Developed an AI agent with persistent memory using SQLite.

### Implemented Features

- Saves user information in an SQLite database.
- Retrieves previously stored information using the memory search tool.
- Performs calculations using the calculator tool.
- Retains stored information after restarting the agent.

### Testing

- Successfully saved user information.
- Retrieved previously stored information.
- Tested calculator functionality.
- Verified memory persistence after restarting the agent.

### Screenshots

- `memory_save_test.png.png` – Saving user information.
- `memory_persistence_test.png.png` – Testing memory persistence after restarting the agent.

---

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

- `rag_agent_start.png.png` – RAG Agent startup.
- `rag_search_test.png.png` – RAG Search test.
- `rag_calculator_test.png.png` – Calculator test.
- `rag_memory_test.png.png` – Memory Search test.

### Observation

The RAG system processed 35 pages and created 54 text chunks. However, it could not find the attendance requirement in the available documents. This demonstrates the importance of using relevant and reliable knowledge sources.

---

## Part D – AI Agent with Google Calendar

### Overview

This part focuses on integrating Google Calendar with a Python-based AI agent. The agent allows users to create calendar events and check their daily schedules using the Google Calendar API.

### Features Implemented

- Google Calendar Authentication using OAuth 2.0.
- Create New Event – Creates calendar events with a title, date, start time, and end time.
- Check Today's Schedule – Retrieves events scheduled for the current day.
- Exit – Allows users to safely exit the agent.

### Technologies Used

- Python
- Ollama
- Google Calendar API
- Google OAuth 2.0
- Google API Python Client

### Testing

- Successfully connected the Python agent to Google Calendar.
- Created an event named `PUSL3205 Calendar Agent Test`.
- Successfully created an event for 1 December 2026, from 10:00 AM to 10:30 AM.
- Tested the Today's Schedule feature.
- Successfully exited the agent.

### Screenshots

- `calendar_event_created.png.png` – Successful Google Calendar event creation.
- `calendar_schedule_test.png.png` – Today's Schedule test.
- `calendar_agent_exit.png.png` – Agent exit confirmation.

### Observation

The Google Calendar integration successfully created an event in the user's Google Calendar. The schedule-checking feature also executed successfully and displayed that no events were scheduled for the current day.

---

## Part E – AI Agent Workflow using n8n and Ollama

### Overview

This part focuses on building an AI agent workflow using n8n and Ollama. The workflow integrates a chat interface, an AI Agent, a local language model, and Google Calendar to automate calendar-related tasks.

### Workflow Components

- When Chat Message Received – Starts the workflow when a user sends a chat message.
- AI Agent – Processes user requests and decides which tools to use.
- Ollama Chat Model – Provides local language model capabilities.
- Create an Event in Google Calendar – Creates calendar events.
- Get Many Events in Google Calendar – Retrieves calendar events.

### Technologies Used

- n8n
- Ollama
- Google Calendar API
- Docker
- AI Agents
- Workflow Automation

### Testing

- Successfully created the n8n workflow.
- Connected the AI Agent with the Ollama Chat Model.
- Integrated Google Calendar event creation.
- Integrated Google Calendar event retrieval.
- Tested the workflow using the n8n chat interface.

### Screenshots

- `n8n_workflow_overview.png.png` – Complete n8n workflow structure.
- `n8n_workflow_test-overview.png.png` – n8n workflow testing.

### Observation

The workflow demonstrates how an AI agent can interact with external tools through n8n. It combines a local language model with Google Calendar integration to support automated calendar operations.

---

## Conclusion

This practical provided hands-on experience in developing tool-using AI agents with Ollama and Python. It covered tool integration, persistent memory, Retrieval-Augmented Generation, Google Calendar integration, and workflow automation using n8n.

Through these tasks, practical knowledge was gained in building AI agents that can interact with tools, retrieve information, remember previous interactions, and automate tasks.
