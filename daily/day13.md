# Day 13 – Building My First AI Agent in n8n

**Date:** 02 January 2027

## Objective
Built my first autonomous AI Agent using n8n for the StudyBuddy project.

## Components Used
- Chat Trigger
- AI Agent
- Groq Chat Model (`openai/gpt-oss-120b`)
- Simple Memory (Context Window: 5)
- Wikipedia Tool
- Calculator Tool

## System Message
Created a friendly StudyBuddy AI assistant for beginners that:
- Provides clear and concise explanations.
- Uses Wikipedia for background facts and dates.
- Uses Calculator for arithmetic.
- Remembers previous conversation context.
- Ends explanations with a check-your-understanding question.

## Testing Results

| Test | Input | Result |
|---|---|---|
| 1 | Introduced attention mechanisms as my study topic | Passed |
| 2 | Asked about the Transformer paper | Passed |
| 3 | Calculated 512 × 512 | Passed – 262,144 |
| 4 | Asked what topic I was studying | Passed – Attention mechanisms |

## What I Learned
- Difference between a basic LLM Chain and an AI Agent.
- How AI Agents select and use tools.
- How Simple Memory maintains conversation context.
- How to inspect workflow execution logs.
- How to build an AI-powered conversational workflow in n8n.

## Outcome
Successfully built and tested StudyBuddy AI Agent with Groq, Wikipedia, Calculator and Simple Memory.

**Project Version:** StudyBuddy v0.3