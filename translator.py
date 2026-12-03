from utils import load_json

def get_languages():

    return load_json("data/languages.json")


def translate(text, language):

    return text