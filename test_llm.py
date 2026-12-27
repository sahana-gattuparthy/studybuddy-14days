from studybuddy.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "What is Artificial Intelligence? Explain in 2 sentences."
)

print(response.content)