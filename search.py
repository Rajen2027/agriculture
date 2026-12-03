from dataset import load_dataset

def search_question(question):

    dataset = load_dataset()

    question = question.lower().strip()

    for item in dataset:

        if question == item["question"].lower():

            return item

    return None