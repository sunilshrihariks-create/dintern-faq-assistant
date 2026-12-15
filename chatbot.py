
import os
import json
import re
from difflib import SequenceMatcher

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "faq_data.json"), encoding="utf-8") as file:
    FAQS = json.load(file)["faqs"]

STOP_WORDS = {
    "the", "is", "are", "a", "an", "to", "for", "of", "in",
    "on", "how", "what", "where", "when", "can", "i", "do",
    "my", "me", "please", "could", "would", "tell", "about",
    "which", "list", "give", "available", "there", "any"
}

FALLBACK = (
    "Sorry, I couldn't find an answer to your question. "
    "Please contact the college office or try asking differently."
)

def normalize(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())

def get_keywords(text):
    return set(normalize(text).split()) - STOP_WORDS

def get_response(user_input):
    if not user_input.strip():
        return "Please enter a question so I can help you."

    query = normalize(user_input)
    query_words = get_keywords(query)

    if not query_words:
        return "Please enter a more specific question."

    best_score = 0
    best_answer = None

    for faq in FAQS:
        phrases = [faq["question"]] + faq["keywords"]

        for phrase in phrases:
            phrase_words = get_keywords(phrase)

            if not phrase_words:
                continue

            # Exact keyword match
            if query_words == phrase_words:
                return faq["answer"]

            common_words = query_words & phrase_words

            # Calculate keyword overlap
            precision = len(common_words) / len(query_words)
            recall = len(common_words) / len(phrase_words)

            if precision + recall > 0:
                overlap_score = (
                    2 * precision * recall /
                    (precision + recall)
                )
            else:
                overlap_score = 0

            # Calculate text similarity
            similarity = SequenceMatcher(
                None,
                query,
                normalize(phrase)
            ).ratio()

            # Require meaningful keyword overlap
            if len(common_words) == 0:
                score = 0
            else:
                score = max(overlap_score, similarity)

            # Penalize weak matches
            if precision < 0.40:
                score = min(score, 0.40)

            if score > best_score:
                best_score = score
                best_answer = faq["answer"]

    if best_score >= 0.65 and best_answer:
        return best_answer

    return FALLBACK


if __name__ == "__main__":
    print("=" * 50)
    print("       CAMPUS FAQ ASSISTANT")
    print("=" * 50)
    print("Type 'exit' to close the chatbot.")

    while True:
        question = input("\nYou: ")

        if question.lower().strip() in ["exit", "quit"]:
            print("Assistant: Thank you! Have a great day.")
            break

        response = get_response(question)
        print("Assistant:", response)
