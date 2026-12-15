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
