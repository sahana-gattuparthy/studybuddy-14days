\# Day 11 - RAG Chatbot with Sources



\## Objective

Built a Retrieval-Augmented Generation (RAG) chatbot for StudyBuddy that answers questions using uploaded study materials.



\## Work Completed

\- Created a RAG chain using LangChain.

\- Connected the existing Chroma vector database retriever.

\- Used Hugging Face sentence-transformer embeddings.

\- Retrieved relevant document chunks based on user questions.

\- Generated answers using the retrieved context.

\- Added source filenames and page numbers.

\- Integrated the RAG chatbot into the Streamlit application.

\- Tested questions with answers available and unavailable in the notes.



\## Technologies Used

\- Python

\- LangChain

\- ChromaDB

\- Hugging Face Embeddings

\- Streamlit

\- Ollama / Groq LLM



\## Testing

\- Tested questions related to Microsoft Excel.

\- Tested questions related to Excel functions and Pivot Tables.

\- Tested questions related to Power BI.

\- Verified source filenames and page numbers.

\- Tested an unrelated question to check unknown-answer handling.



\## Outcome

Successfully integrated a source-aware RAG chatbot into StudyBuddy. It retrieves relevant information from study PDFs and provides answers with source references instead of relying only on general model knowledge.

