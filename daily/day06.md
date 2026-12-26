# Day 6 – A Chatbot That Remembers

## Objective
To build a chatbot that remembers previous conversations using chat history.

## What I Learned
1. LLMs are stateless by default.
2. Chat history helps an LLM remember previous messages.
3. System messages define the chatbot's personality.
4. Long conversations use more tokens.
5. Trimming helps control conversation history.

## Implementation
- Created `studybuddy/chat.py`.
- Created `chat_test.py`.
- Used SystemMessage and HumanMessage.
- Used `get_llm()` to generate responses.
- Kept the system message and last four messages in history.

## Memory Testing

**Test 1:** Shared my name and exam date.

**Test 2:** Asked unrelated questions.

**Test 3:** Asked StudyBuddy to recall my name and exam date.

## Observations

- Before trimming: [Write what StudyBuddy remembered.]
- After trimming: [Write what StudyBuddy remembered or forgot.]
  
## Conclusion
I learned how chat history allows an LLM to remember previous conversations and how trimming controls the amount of stored history.

