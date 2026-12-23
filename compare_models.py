import os
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

models = {
    "Groq Large": ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    ),

    "Groq Small": ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    ),

    "Ollama Local": ChatOllama(
        model="llama3.2",
        temperature=0
    )
}

prompts = [
    "What is Generative AI? Explain in 3 simple sentences.",
    "Explain Python loops to a beginner with one simple example.",
    "Why is data cleaning important in data analytics? Give 3 points."
]

for name, model in models.items():
    print("\nMODEL:", name)

    for prompt in prompts:
        start = time.time()
        answer = model.invoke(prompt).content
        duration = time.time() - start

        print("\nQuestion:", prompt)
        print("Answer:", answer)
        print("Time:", round(duration, 2), "seconds")
        print("-" * 40)