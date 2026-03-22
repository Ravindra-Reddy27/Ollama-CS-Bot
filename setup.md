# Ollama-CS-Bot — Setup Guide

---

## Requirements

| Requirement | Notes |
|-------------|-------|
| Python 3.8+ | Any recent 3.x version works |
| Ollama | Installed and running locally |

---

## 1. Install Ollama

Download and install from [ollama.com](https://ollama.com) for your OS.

---

## 2. Pull the Model

```bash
ollama pull llama3.2:1b
```

---

## 3. Clone & Install Dependencies

```bash
git clone https://github.com/Ravindra-Reddy27/Ollama-CS-Bot.git
cd Ollama-CS-Bot
```

---

## 4. Run the Chatbot

Ensure Ollama is running in the background, then:

```bash
python chatbot.py
```

---

## 5. Score the Results

Open `eval/results.md` and manually fill in scores (1–5) for each query across three criteria:

| Criterion | Description |
|-----------|-------------|
| Relevance | Does the response address the query? |
| Coherence | Is it clear and grammatical? |
| Helpfulness | Is it useful and actionable? |
