from transformers import pipeline
import re

# ✅ NEW SUPPORTED TASK
pipe = pipeline(
    "text-generation",   # ✅ supported
    model="google/flan-t5-base"
)

def generate_answer(question, docs):

    context = "\n".join(docs)

    prompt = f"""
You are an AI assistant.

Answer the question ONLY from the given context.
If the answer is not in the context, say "I don't know".

Give a clear, structured answer.

Context:
{context}

Question:
{question}

Answer:
"""

    result = pipe(prompt, max_new_tokens=200)

    output = result[0]["generated_text"]

    # ✅ Clean output
    cleaned_output = re.sub(r"\s+", " ", output).strip()

    return cleaned_output