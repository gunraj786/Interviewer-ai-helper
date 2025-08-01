import os
os.environ['CURL_CA_BUNDLE'] = ''  # disables SSL verification

from transformers import pipeline

classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

CATEGORIES = ["Machine Learning", "Deep Learning", "NLP", "Python", "Data Science"]

def classify_question(question):
    result = classifier(question, CATEGORIES)
    return result['labels'][0]  # Most likely label
