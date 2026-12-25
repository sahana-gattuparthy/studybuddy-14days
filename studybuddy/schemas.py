
from pydantic import BaseModel, Field


# One flashcard
class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")


# Collection of five flashcards
class FlashcardSet(BaseModel):
    topic: str = Field(description="The topic of the flashcards")
    cards: list[Flashcard] = Field(description="Exactly five flashcards")


# One quiz question
class QuizQuestion(BaseModel):
    question: str = Field(description="A multiple-choice question")
    options: list[str] = Field(
        description="Exactly four answer options"
    )
    correct_index: int = Field(
        description="Index of the correct option, from 0 to 3"
    )
class QuizSet(BaseModel):
    questions: list[QuizQuestion] = Field(
        description="Exactly three quiz questions"
    )