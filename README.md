# 🧠 Chatbot with Memory (Redis)

AI chatbot that remembers your conversation history using Redis — memory persists even if you close the browser or restart the app.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange)
![Redis](https://img.shields.io/badge/Redis-Memory_Store-red)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-green)

## 🚀 Features

- 🧠 Persistent memory using Redis — survives browser refresh
- 👤 Multiple session IDs — different users, different memories
- 🔢 Configurable memory window (how many messages to remember)
- 🗑️ One-click memory clear per session
- ⚡ Fast Redis reads/writes for real-time chat

## 🧠 What You Learn

| Topic | Concept |
|-------|---------|
| Redis | Key-value store for chat history |
| Session Management | Multiple users with separate memories |
| Memory Window | Sliding context window for LLMs |
| Persistent State | Memory beyond browser session |

## ⚙️ Setup

```bash
git clone https://github.com/pramod019g-oss/chatbot-with-memory.git
cd chatbot-with-memory
pip install -r requirements.txt
cp .env.example .env
# Add your OpenAI API key to .env
```

### Start Redis (required)

**Option 1 — Docker (easiest):**
```bash
docker run -d -p 6379:6379 redis
```

**Option 2 — Windows:**
Download from https://github.com/microsoftarchive/redis/releases

**Option 3 — Mac:**
```bash
brew install redis && brew services start redis
```

### Run the app
```bash
streamlit run app.py
```

## 💡 How It Works

```
User message
    ↓
Save to Redis (rpush chat_history:{session_id})
    ↓
Fetch last N messages (lrange)
    ↓
Send to GPT-4 with full history
    ↓
Save response to Redis
    ↓
Display in Streamlit
```

## 📁 Project Structure

```
chatbot-with-memory/
├── app.py           # Streamlit UI
├── memory_chat.py   # Redis memory + GPT-4 logic
├── requirements.txt
├── .env.example
└── README.md
```

## 🗺️ Part of 30 AI Projects Series

**Project 7/30** in the [AI Engineer Projects](https://github.com/pramod019g-oss) series.

| # | Project | Topic |
|---|---------|-------|
| 01 | [Resume Analyzer](https://github.com/pramod019g-oss/resume-analyzer) | Prompt engineering |
| 02 | [YouTube Summarizer](https://github.com/pramod019g-oss/youtube-summarizer) | Summarization |
| 03 | [PDF Chat RAG](https://github.com/pramod019g-oss/pdf-chat-rag) | Basic RAG |
| 04 | [Multi-Doc RAG](https://github.com/pramod019g-oss/multi-doc-rag) | Multi-source RAG |
| 05 | [Hybrid Search](https://github.com/pramod019g-oss/hybrid-search) | BM25 + Vector |
| 06 | [AI Contract Reviewer](https://github.com/pramod019g-oss/ai-contract-reviewer) | Document understanding |
| 07 | Chatbot with Memory ← you are here | Redis memory |
