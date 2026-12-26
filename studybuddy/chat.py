from langchain_core.messages import HumanMessage
from studybuddy.llm import get_llm


def chat(history, user_text):
    llm = get_llm()

    history.append(HumanMessage(content=user_text))

    history = [history[0]] + history[-4:]

    reply = llm.invoke(history)

    history.append(reply)

    return reply.content, history