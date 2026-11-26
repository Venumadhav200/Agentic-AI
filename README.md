# 🤖 Agentic AI – Intelligent Conversational Problem-Solving Assistant

An AI-powered conversational assistant designed to answer questions, assist with programming tasks, and analyze documents using Large Language Models (LLMs) and a modular agent-based architecture.

## 🚀 Live Demo

**Try the application here :&#x20;**[https://agentic-ai-drv2qtgcxzzuqrewch3md9.streamlit.app/](https://agentic-ai-drv2qtgcxzzuqrewch3md9.streamlit.app/)



## 📌 Project Overview

Agentic AI is an intelligent assistant that provides multiple types of support through a single chat interface. It uses a FastAPI backend, Streamlit frontend, and Groq API to process user queries and generate AI-powered responses.

Users can ask general questions, get programming assistance, and submit document text for summarization and analysis.

## ✨ Features

- **General Conversation:** Interact with the AI assistant and ask questions.
- **Coding Assistance:** Get help with programming questions and code-related problems.
- **Document Analysis:** Paste document text and receive summaries and extracted keywords.
- **Conversational Interface:** Interact through a simple chat-based interface.
- **Conversation History:** Maintains conversation history during the current session.
- **AI-Powered Responses:** Uses Groq-hosted language models to generate responses.

## 🏗️ System Architecture

The project follows a frontend-backend architecture:

1. **Streamlit Frontend:** Provides the user interface and collects questions and document text.
2. **FastAPI Backend:** Receives requests and processes them through the application logic.
3. **Agent Modules:** Contains modules for manager, coding, document analysis, and search-related tasks.
4. **Groq API:** Generates AI-powered responses using the configured language model.

## 🛠️ Technologies Used

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Core programming language |
| Streamlit  | Frontend interface        |
| FastAPI    | Backend API               |
| Groq API   | LLM-powered responses     |
| Pydantic   | Data validation           |
| Requests   | API communication         |
| Uvicorn    | Backend server            |

## 📂 Project Structure

```text
Agentic-AI/
│
├── ai_agent_project/
│   ├── backend/
│   │   ├── main.py
│   │   ├── manager_agent.py
│   │   ├── coding_agent.py
│   │   ├── agent_doc.py
│   │   ├── agent_search.py
│   │   ├── memory_store.py
│   │   └── requirements.txt
│   │
│   ├── frontend/
│   │   └── app.py
│   │
│   ├── tests/
│   └── archive/
│
├── requirements.txt
└── README.md
```

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Venumadhav200/Agentic-AI.git
cd Agentic-AI
```

### 2. Install dependencies

```bash
pip install -r ai_agent_project/backend/requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get an API key from [Groq Console](https://console.groq.com/).

### 4. Start the Backend

```bash
uvicorn backend.main:app --app-dir ai_agent_project --host 0.0.0.0 --port 8000
```

### 5. Start the Frontend

Open another terminal:

```bash
streamlit run ai_agent_project/frontend/app.py
```

The application will open in your browser.

## ☁️ Deployment

The project is deployed using:

- **Frontend:** Streamlit Community Cloud
- **Backend:** Render

The Streamlit frontend communicates with the deployed FastAPI backend through its API endpoint.

## 🔮 Future Enhancements

- PDF and DOCX document upload support.
- Persistent conversation memory.
- Improved agent orchestration.
- Real-time web search integration.
- User authentication and session management.

## 👨‍💻 Author

**D Venu Madhav**

B.Tech – Computer Science and Engineering

GitHub: [Venumadhav200](https://github.com/Venumadhav200)

---

⭐ If you find this project interesting, consider giving the repository a star!
