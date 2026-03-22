import requests
import json
import os

# ── Constants 
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME      = "llama3.2:1b"
RESULTS_FILE    = "eval/results.md"
ZERO_SHOT_FILE  = "prompts/zero_shot_template.txt"
ONE_SHOT_FILE   = "prompts/one_shot_template.txt"

# ── 20 E-commerce Queries 
QUERIES = [
    "What payment methods do you accept on your website?",

    "Do you ship internationally, or only domestically?",

    "How can I get a detailed invoice or receipt for my purchase?",

    "The item I want is out of stock; can I be notified when it returns?",

    "How do I delete my account and all my saved data?",

    "Can I split my payment between a gift card and a credit card?",

    "Are customs fees and import taxes included in the shipping cost?",

    "My promo code expired yesterday, is there any way I can still use it?",

    "How do I change the email address associated with my account?",

    "Do you offer price matching if an item goes on sale right after I buy it?",

    "Can I add another item to an order I have already submitted?",

    "How many days do I have to initiate a return after receiving my package?",

    "Is there a warranty or guarantee provided for your products?",

    "My tracking link says invalid tracking number, what should I do?",

    "Do you offer expedited or overnight shipping options?",

    "Am I allowed to return a clearance or final sale item?",

    "How do I check the balance of my store credit or loyalty points?",

    "The website keeps crashing when I try to complete my purchase.",

    "Where can I find a sizing guide for your apparel?",

    "Will I receive an email notification when my return is fully processed?"
]

# ── Load Template  
def load_template(filepath):
    with open(filepath, "r") as f:
        return f.read()

# ── Query Ollama  ─
def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(
            OLLAMA_ENDPOINT,
            json=payload,
            timeout=120
        )
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"  [ERROR] {e}")
        return "Error: Could not get response."

# ── Main  
def main():
    print(" Ollama-CS-Bot Chatbot Starting...\n")

    # Load templates
    zero_template = load_template(ZERO_SHOT_FILE)
    one_template  = load_template(ONE_SHOT_FILE)

    os.makedirs("eval", exist_ok=True)

    with open(RESULTS_FILE, "w") as f:

        # Write header
        f.write("# Ollama-CS-Bot Evaluation Results\n\n")
        f.write("## Scoring Rubric\n\n")
        f.write("- **Relevance (1-5):** Does the response address the query?\n")
        f.write("- **Coherence (1-5):** Is it grammatically correct and clear?\n")
        f.write("- **Helpfulness (1-5):** Is it useful and actionable?\n\n")
        f.write("---\n\n")
        f.write("## Results Table\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance | Coherence | Helpfulness |\n")
        f.write("|---------|---------------|-----------------|----------|-----------|-----------|-------------|\n")

        for i, query in enumerate(QUERIES, start=1):
            print(f"{i}. {query}")

            # Zero-Shot
            zero_prompt    = zero_template.replace('"{query}"', f'"{query}"')
            zero_response  = query_ollama(zero_prompt)
            print("Zero Shot Done")

            # One-Shot
            one_prompt     = one_template.replace('"{query}"', f'"{query}"')
            one_response   = query_ollama(one_prompt)
            print("One Shot Done\n")

            # Clean text for table
            q  = query.replace("|", "-")
            zr = zero_response.replace("\n", " ").replace("|", "-")[:250]
            or_ = one_response.replace("\n", " ").replace("|", "-")[:250]

            # Write rows
            f.write(f"| {i} | {q} | Zero-Shot | {zr} | | | |\n")
            f.write(f"| {i} | {q} | One-Shot  | {or_} | | | |\n")
            f.flush()

    print(" All 20 queries done!")
    print(" Check out eval/results.md and fill in your scores.")

if __name__ == "__main__":
    main()