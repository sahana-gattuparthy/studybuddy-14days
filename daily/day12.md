# Day 12 - Introduction to n8n

## Objective
Learn workflow automation using n8n and connect an API with an AI language model.

## What I Built
Created a StudyBuddy workflow using n8n with the following nodes:

1. Manual Trigger - Starts the workflow manually.
2. HTTP Request - Fetches information about Transformer architecture from Wikipedia.
3. Edit Fields - Selects and prepares the title and extracted content.
4. Basic LLM Chain - Sends the topic and content to the AI model.
5. Groq Chat Model - Generates a beginner-friendly explanation.

## Workflow
Manual Trigger -> HTTP Request -> Edit Fields -> Basic LLM Chain -> Groq Chat Model

## Result
Successfully executed the workflow. The AI generated a simple explanation of Transformer architecture in three beginner-friendly bullet points.

## What I Learned
- Basics of n8n workflow automation.
- How to connect nodes and pass data between them.
- How to make HTTP API requests.
- How to connect a Groq LLM to an n8n workflow.
- How to export a workflow as JSON.

## Files
- `n8n/day12-intro-workflow.json`
