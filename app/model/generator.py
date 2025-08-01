
# app/model/generator.py
from transformers import pipeline

# Load the answer generation model
generator = pipeline("text2text-generation", model="google/flan-t5-small")

def generate_answer(question):
    prompt = f"Answer the interview question: {question}"
    result = generator(prompt, max_length=128, do_sample=True)
    return result[0]['generated_text']
