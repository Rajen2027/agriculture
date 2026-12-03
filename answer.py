from search import search_question
from model import ask_ai

def generate_answer(question):

    result = search_question(question)

    if result:

        return result["answer"]

    return ask_ai(question)