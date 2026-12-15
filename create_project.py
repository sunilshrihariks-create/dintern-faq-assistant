
import os
import json

PROJECT = os.path.dirname(os.path.abspath(__file__))

os.makedirs(os.path.join(PROJECT, "tests"), exist_ok=True)
os.makedirs(os.path.join(PROJECT, "screenshots"), exist_ok=True)

# 1. FAQ KNOWLEDGE BASE
faqs = [
    {"question": "What are the college working hours?", "keywords": ["college timings", "working hours", "college time"], "answer": "The college working hours are from 9:00 AM to 4:00 PM on regular working days."},
    {"question": "When does the library open?", "keywords": ["library timing", "library opening", "library hours"], "answer": "Please contact the college library for its current opening and closing timings."},
    {"question": "How can I apply for a bus pass?", "keywords": ["bus pass", "college bus", "transport application"], "answer": "Contact the college transport department to apply for a bus pass."},
    {"question": "Where is the examination section?", "keywords": ["exam section", "examination office", "exam department"], "answer": "Contact the college office to know the location of the examination section."},
    {"question": "How do I pay my college fees?", "keywords": ["fee payment", "pay fees", "college fee"], "answer": "Contact the accounts department for information about college fee payment."},
    {"question": "How can I get my student ID card?", "keywords": ["identity card", "id card", "student card"], "answer": "Contact the college office to request a new or replacement student ID card."},
    {"question": "How can I contact the placement cell?", "keywords": ["placement office", "placements", "career guidance"], "answer": "Contact the college placement and training department for placement-related information."},
    {"question": "Are there any sports facilities?", "keywords": ["sports", "playground", "sports facilities"], "answer": "Contact the physical education department for information about sports facilities."},
    {"question": "How can I join a college club?", "keywords": ["student club", "join club", "technical club", "cultural club"], "answer": "Contact the respective club coordinators to learn about membership and activities."},
    {"question": "How do I apply for leave?", "keywords": ["leave application", "absence", "leave request"], "answer": "Submit a leave application to your class teacher or follow your department's leave procedure."},
    {"question": "Where can I find the academic calendar?", "keywords": ["academic schedule", "college calendar", "semester dates"], "answer": "Check the college website or contact your department for the latest academic calendar."},
    {"question": "How can I get a bonafide certificate?", "keywords": ["bonafide", "study certificate", "student certificate"], "answer": "Contact the college administrative office to request a bonafide certificate."},
    {"question": "What should I do if I lose my ID card?", "keywords": ["lost id", "missing identity card", "replacement card"], "answer": "Report the lost ID card to the college office and request a replacement."},
    {"question": "How can I access the college Wi-Fi?", "keywords": ["wifi", "internet access", "wireless network"], "answer": "Contact the college IT support team for Wi-Fi access details."},
    {"question": "Where can I find internship opportunities?", "keywords": ["internships", "internship opportunities", "training opportunities"], "answer": "Check placement cell announcements and official internship notifications."},
    {"question": "How can I contact my department?", "keywords": ["department office", "hod", "faculty contact"], "answer": "Contact your department office or class coordinator for assistance."},
    {"question": "What is the procedure for exam registration?", "keywords": ["exam application", "exam form", "register for exams"], "answer": "Follow the examination registration instructions issued by your college and university."},
    {"question": "Where can I get my timetable?", "keywords": ["class schedule", "lecture timetable", "time table"], "answer": "Get your class timetable from your department or college notice board."},
    {"question": "Is there a canteen on campus?", "keywords": ["food", "canteen", "cafeteria"], "answer": "Please check with the college administration for canteen facilities and operating hours."},
    {"question": "How can I get my semester results?", "keywords": ["exam results", "semester marks", "result"], "answer": "Check your semester results through the official university results portal."}
]

with open(os.path.join(PROJECT, "faq_data.json"), "w", encoding="utf-8") as file:
    json.dump({"faqs": faqs}, file, indent=4)

# 2. CHATBOT LOGIC
chatbot_code = r'''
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
    "my", "me", "please", "could", "would", "tell", "about"
}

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

    best_score = 0
    best_answer = None

    for faq in FAQS:
        phrases = [faq["question"]] + faq["keywords"]

        for phrase in phrases:
            normalized_phrase = normalize(phrase)
            phrase_words = get_keywords(normalized_phrase)

            if query == normalized_phrase:
                return faq["answer"]

            if not query_words or not phrase_words:
                continue

            overlap = len(query_words & phrase_words) / len(phrase_words)

            similarity = SequenceMatcher(
                None, query, normalized_phrase
            ).ratio()

            score = max(overlap, similarity)

            if query_words.issubset(phrase_words):
                score = max(score, 0.85)

            if score > best_score:
                best_score = score
                best_answer = faq["answer"]

    if best_score >= 0.55:
        return best_answer

    return (
        "Sorry, I couldn't find an answer to your question. "
        "Please contact the college office or try asking differently."
    )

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

        print("Assistant:", get_response(question))
'''

with open(os.path.join(PROJECT, "chatbot.py"), "w", encoding="utf-8") as file:
    file.write(chatbot_code.strip() + "\n")

# 3. STREAMLIT INTERFACE
app_code = r'''
import streamlit as st
from chatbot import get_response

st.set_page_config(
    page_title="Campus FAQ Assistant",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Campus FAQ Assistant")
st.caption("Your virtual assistant for common campus questions.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! Welcome to Campus FAQ Assistant. How can I help you today?"
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask your campus question..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    response = get_response(prompt)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.write(response)

if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()
'''

with open(os.path.join(PROJECT, "app.py"), "w", encoding="utf-8") as file:
    file.write(app_code.strip() + "\n")

# 4. AUTOMATED TESTING
test_code = r'''
import sys
import os

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from chatbot import get_response

def test_faq_queries():
    queries = [
        "What are the college working hours?",
        "library timing",
        "How to apply for bus pass?",
        "Where is the exam section?",
        "How to pay fees?",
        "I need a student ID card",
        "Tell me about placements",
        "Are sports facilities available?",
        "How do I join a club?",
        "How can I apply for leave?"
    ]

    for query in queries:
        response = get_response(query)
        assert response
        assert "Sorry, I couldn't find an answer" not in response

def test_unknown_question():
    response = get_response(
        "What is the best restaurant in Paris?"
    )
    assert "Sorry" in response

def test_another_unknown_question():
    response = get_response(
        "How can I book a flight to London?"
    )
    assert "Sorry" in response

def test_empty_question():
    assert "Please enter a question" in get_response("")

def test_whitespace_question():
    assert "Please enter a question" in get_response("   ")

def test_case_insensitivity():
    assert get_response("LIBRARY TIMING") == get_response("library timing")
'''

with open(os.path.join(PROJECT, "tests", "test_chatbot.py"), "w", encoding="utf-8") as file:
    file.write(test_code.strip() + "\n")

# 5. REQUIREMENTS
requirements = """streamlit>=1.40.0
pytest>=8.0.0
"""

with open(os.path.join(PROJECT, "requirements.txt"), "w", encoding="utf-8") as file:
    file.write(requirements)

# 6. README
readme = """# Campus FAQ Assistant

A rule-based campus FAQ chatbot built using Python, JSON and Streamlit.

## Features

- 20 campus FAQ question-answer pairs.
- JSON-based knowledge base.
- Text normalization.
- Keyword matching and similarity matching.
- Helpful fallback for unknown questions.
- Interactive Streamlit chat interface.
- Automated testing using pytest.

## Technologies

- Python
- JSON
- Streamlit
- Regex
- Difflib
- Pytest

## Requirements

- Python 3.10 or later
- pip

## Installation

Create a virtual environment:

```bash
py -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the application

```bash
streamlit run app.py
```

## Run tests

```bash
pytest -v
```

## Dataset

The project uses a locally created synthetic campus FAQ dataset stored in faq_data.json. No private data or paid API is used.

## Limitations

- The chatbot only answers questions covered by its FAQ dataset.
- Similarity matching may occasionally select an incorrect answer.
- It does not understand conversation context.
- Sample answers should be updated to reflect the institution's official policies.
"""

with open(os.path.join(PROJECT, "README.md"), "w", encoding="utf-8") as file:
    file.write(readme)

# 7. GITIGNORE
gitignore = """venv/
__pycache__/
.pytest_cache/
*.pyc
.env
"""

with open(os.path.join(PROJECT, ".gitignore"), "w", encoding="utf-8") as file:
    file.write(gitignore)

# 8. DISPLAY GENERATED FILES
print("\n" + "=" * 55)
print("DINTERN FAQ ASSISTANT PROJECT CREATED SUCCESSFULLY!")
print("=" * 55)

print("\nProject location:", PROJECT)
print("\nGenerated files:")

for root, dirs, files in os.walk(PROJECT):
    dirs[:] = [d for d in dirs if d != "venv"]

    for filename in files:
        print(os.path.relpath(os.path.join(root, filename), PROJECT))

print("\nNext steps:")
print("1. Install dependencies: pip install -r requirements.txt")
print("2. Run app: streamlit run app.py")
print("3. Run tests: pytest -v")
