# Ollama-CS-Bot

Offline e-commerce chatbot powered by Ollama & Llama 3.2.  
Compares zero-shot vs one-shot prompting across 20 customer queries.  
Private, local, and free — no cloud, no API keys required.

---

## What Is This?

**Ollama-CS-Bot** is a fully offline AI customer support chatbot built for a fictional store called **CS-Bot**. It runs Meta's **Llama 3.2 1B** model locally via **Ollama**, meaning no data ever leaves your machine.

The core experiment: does giving a model one example (one-shot) make it more useful than giving it instructions alone (zero-shot)?

---

## Project Layout

```
Ollama-CS-Bot/
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
├── eval/
│   └── results.md
├── chatbot.py
├── setup.md
├── report.md
└── README.md
```

---

## Stack

| Component | Role |
|-----------|------|
| Python 3.8+ | Scripting & orchestration |
| Ollama | Local LLM runtime |
| Llama 3.2 1B | Inference model |
| Requests | HTTP calls to Ollama API |

---

## Getting Started

```bash
# Clone the repository
git clone https://github.com/Ravindra-Reddy27/Ollama-CS-Bot.git
cd Ollama-CS-Bot

# Pull the model
ollama pull llama3.2:1b


# Run the chatbot
python chatbot.py
```

---

## Results

Evaluated across 20 customer queries on three criteria: relevance, coherence, and helpfulness.

| Prompting Method | Avg Relevance | Avg Coherence | Avg Helpfulness |
|------------------|:-------------:|:-------------:|:---------------:|
| Zero-Shot | 4.45 | 4.90 | 4.05 |
| One-Shot | 3.40 | 3.90 | 3.05 |

**Zero-shot outperformed one-shot across all three dimensions.**

---

## Key Findings

- Zero-shot produced consistent, helpful responses across all 20 queries.
- One-shot failed on 4 queries, returning *"I can't help with that"* refusals.
- Both approaches performed comparably on simple, direct questions.
- One-shot showed notable weakness on sensitive topics such as payment security — the provided example likely biased the model toward over-caution.

---

## Known Limitations

- No access to real-time order or inventory data.
- Model may hallucinate store policies that don't exist.
- Noticeably slow on CPU-only hardware.
- No memory between queries — each prompt is stateless.

---

## Documentation

| Document | Description |
|----------|-------------|
| [`eval/results.md`](eval/results.md) | Full evaluation data and per-query scores |
| [`report.md`](report.md) | Analysis, methodology, and conclusions |
| [`setup.md`](setup.md) | Step-by-step environment setup guide |

