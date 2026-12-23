# Day 3 – Open and Closed Models

**Date:** 23/12/2026

## Objective
To understand the difference between cloud-based and locally running AI models and compare their performance.

## Models Tested
1. Groq Large – GPT-OSS 120B
2. Groq Small – GPT-OSS 20B
3. Ollama Local – Llama 3.2

## Model Comparison

| Model | Total Time | Average Quality |
|---|---:|---:|
| Groq Large | 6.32 sec | 5/5 |
| Groq Small | 4.29 sec | 5/5 |
| Ollama Llama 3.2 | 61.96 sec | 4/5 |

## Observations
- Groq Small was the fastest in my experiment.
- Groq Large provided detailed and accurate answers.
- Ollama successfully ran on my laptop without using Groq.
- Local execution was slower than cloud execution.

## Learning Outcomes
- Learned about open-weight and closed models.
- Understood cloud-based and local AI execution.
- Used Ollama with LangChain.
- Compared three AI models using identical prompts.
- Learned how to measure response time and evaluate answer quality.

## Conclusion
I learned that different AI models have different strengths. Groq was faster in my experiment, while Ollama provided local execution. I would choose Groq Small for StudyBuddy when speed is important, while keeping Ollama as a local alternative.