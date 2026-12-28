
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Get language model
llm = get_llm()


# Explanation chain
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Revision points chain
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# Generate flashcards
def make_flashcards(topic):
    card_maker = get_llm().with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Make exactly 5 beginner flashcards about {topic}."
    )

    return result


# Generate quiz using JSON mode
def make_quiz(topic):
    quiz_maker = get_llm().with_structured_output(
        QuizSet,
        method="json_mode"
    )

    result = quiz_maker.invoke(
        f"""
        Create exactly 3 beginner multiple-choice questions
        about {topic}.

        Each question must have exactly 4 options.
        The correct_index must be between 0 and 3.

        Return the result as valid JSON with a questions field.
        """
    )

    return result.questions

# Document summarization chain
summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise the following document for a beginner "
    "in 5 clear bullet points:\n\n{text}"
)

summarise_chain = (
    summarise_prompt
    | get_llm()
    | StrOutputParser()
)
