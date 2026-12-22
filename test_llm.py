
from studybuddy.llm import get_llm
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

question = "Explain an LLM using a cricket example in 3 lines."

for temp in [0, 1]:

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temp,
        api_key=os.getenv("GROQ_API_KEY")
    )

    print("\nTEMPERATURE:", temp)

    reply = llm.invoke([
        ("system", "You are a friendly cricket fan."),
        ("human", question)
    ])

    print(reply.content)
    print("-" * 40)
