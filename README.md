# Nolan AI Agent

Nolan AI Agent is an intelligent movie and TV recommendation assistant powered by local LLMs via Ollama. It analyzes user mood and preferences to provide highly personalized recommendations with concise summaries.

## Features
- **Local LLM Integration**: Uses Ollama (default: `qwen2.5:0.5b`) for fast, local inference and summaries.
- **Mood Detection & Preference Extraction**: Understands user context and intent naturally.
- **RAG Pipeline**: Retrieves the best movie and TV show candidates from a local ChromaDB vector database.
- **Multi-Interface**: Can be interacted with via terminal or over a REST API powered by FastAPI.

## Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally.

## Setup Instructions

1. **Clone the repository and enter the directory**:
   ```bash
   git clone <repository_url>
   cd Nolan_AI_Agent
   ```

2. **Create and activate a virtual environment**:
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Prepare Ollama**:
   Ensure the Ollama application is running, then pull the default model used by the application:
   ```bash
   ollama pull qwen2.5:0.5b
   ```

5. **Environment Configuration**:
   The application uses default values for Ollama, but you can override them by creating a `.env` file in the `AI_Agent_Backend` directory:
   ```env
   OLLAMA_MODEL=qwen2.5:0.5b
   OLLAMA_BASE_URL=http://localhost:11434
   ```

## Running the Project

Navigate to the backend directory first:
```bash
cd AI_Agent_Backend
```

### Option 1: Terminal Interface
To chat with the Nolan Agent directly in your terminal, run:
```bash
python run_agent.py
```

### Option 2: REST API (FastAPI)
To serve the agent via an API endpoint, start the FastAPI server:
```bash
uvicorn app:app --reload
```
- The API will be available at: `http://127.0.0.1:8000`
- You can send a POST request to `/recommend` with a JSON payload:
  ```json
  {
      "query": "I am feeling sad and want to watch something uplifting"
  }
  ```
- Explore the interactive API docs at: `http://127.0.0.1:8000/docs`