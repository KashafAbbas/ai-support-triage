import os
import re

DATA_FOLDER = "data"


def load_documents():
    """
    Load all markdown documents from the data folder.
    """
    docs = {}

    for file in os.listdir(DATA_FOLDER):
        if file.endswith(".md"):
            path = os.path.join(DATA_FOLDER, file)

            with open(path, "r", encoding="utf-8") as f:
                docs[file] = f.read()

    return docs


def tokenize(text):
    """
    Convert text into lowercase keywords.
    Removes punctuation.
    """
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.split()


def score_document(query_words, filename, content):
    """
    Score a document based on keyword matches.
    """

    content_words = tokenize(content)
    filename_words = tokenize(filename.replace(".md", ""))

    score = 0

    # score content matches
    for word in query_words:
        score += content_words.count(word)

    # strong boost if keyword appears in filename
    for word in query_words:
        if word in filename_words:
            score += 5

    return score


def search_kb(query):
    """
    Find the best matching document.
    """

    documents = load_documents()
    query_words = tokenize(query)

    best_file = None
    best_score = 0

    for filename, content in documents.items():

        score = score_document(query_words, filename, content)

        if score > best_score:
            best_score = score
            best_file = (filename, content)

    if best_file is None:
        return None

    filename, content = best_file

    return filename, content


def answer_kb(query):
    """
    Return answer + source document.
    """

    result = search_kb(query)

    if result is None:
        return "No relevant information found.", []

    filename, content = result

    answer = f"According to {filename}:\n\n{content[:500]}"

    return answer, [filename]