# Ollama-CS-Bot — Evaluation Report

---

## 1. Introduction

**Ollama-CS-Bot** explores using a local LLM for e-commerce customer support. Running **Llama 3.2 1B** via **Ollama**, it operates fully offline — no cloud dependency, no privacy risk, no cost.

**Objective:** Compare two prompt engineering strategies across 20 customer queries.

| Strategy | Description |
|----------|-------------|
| Zero-Shot | Instructions only, no examples |
| One-Shot | Instructions + one example query-response pair |

---

## 2. Methodology

**Dataset:** 20 queries adapted from the Ubuntu Dialogue Corpus into e-commerce scenarios.

> Original: *"My wifi driver is not working after the update."*  
> Adapted: *"My discount code is not working at checkout."*

**Scoring rubric** — each response manually rated on three criteria (scale 1–5):

| Criterion | Description |
|-----------|-------------|
| Relevance | Does it address the query? |
| Coherence | Is it clear and grammatical? |
| Helpfulness | Is it useful and actionable? |

---

## 3. Results

### Average Scores

| Method | Relevance | Coherence | Helpfulness |
|--------|:---------:|:---------:|:-----------:|
| Zero-Shot | **4.45** | **4.90** | **4.05** |
| One-Shot | 3.40 | 3.90 | 3.05 |

Zero-Shot outperformed One-Shot across all three dimensions.

### Notable Cases

**Best — Zero-Shot Q12** *(Password reset)*  
Clear, step-by-step instructions with correct flow. Scored **5 / 5 / 5**.

**Worst — One-Shot Q18** *(Payment security)*  
Returned *"I can't help with that request."* Scored **1 / 2 / 1**.

### Key Observations

- Zero-Shot produced consistent responses across all 20 queries.
- One-Shot failed outright on 4 queries (Q3, Q13, Q18, Q20) — the included example likely biased the model toward refusal on dissimilar topics.
- Both methods scored equally on simple queries (order tracking, password reset, reviews).

---

## 4. Conclusion

Zero-Shot prompting is more reliable for this task. The single example in One-Shot appears to constrain the model rather than guide it — particularly on queries that diverge from the example's topic or tone.

Llama 3.2 1B handles routine support queries well but is not suitable for sensitive or policy-heavy questions without grounding.

### Limitations

- No real-time order or inventory access
- Prone to hallucinating store policies
- Slow inference on CPU hardware
- No conversation memory between queries
- Limited reasoning capacity at 1B parameters

### Recommended Next Steps

1. Add **RAG** to ground responses in actual policy documents
2. Upgrade to **Llama 3.2 3B** for improved reasoning
3. Implement **few-shot prompting** with 3–5 diverse examples
4. Add **conversation memory** for multi-turn support
5. Build a **Streamlit UI** for interactive testing

