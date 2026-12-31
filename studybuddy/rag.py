
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


retriever = get_retriever()


rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy, a helpful study assistant. "
        "Answer only using the provided context. "
        "If the answer is not available in the context, "
        "say: I don't know from these notes. "
        "Do not make up information. "
        "Include the source file and page number in your answer.\n\n"
        "Context:\n{context}"
    ),
    ("human", "{question}")
])

def format_docs(docs):
    return "\n\n".join(
        f"[Source: {d.metadata.get('source')} | "
        f"Page: {d.metadata.get('page_label', d.metadata.get('page', 'Unknown'))}]\n"
        f"{d.page_content}"
        for d in docs
    )


rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)
def get_sources(question):
    docs = retriever.invoke(question)

    sources = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get(
            "page_label",
            doc.metadata.get("page", "Unknown")
        )

        item = {
            "file": source,
            "page": page
        }

        if item not in sources:
            sources.append(item)

    return sources
