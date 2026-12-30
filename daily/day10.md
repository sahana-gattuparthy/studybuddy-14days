\# Day 10 – Vector Stores and Retrievers



\## Objective

Built a semantic search knowledge base for StudyBuddy using Chroma vector store and LangChain retrievers.



\## Tasks Completed



\- Installed `langchain-chroma`.

\- Created a Chroma vector store with persistent storage.

\- Stored 32 document chunks and their embeddings.

\- Implemented `build\_index()` in `studybuddy/kb.py`.

\- Implemented `get\_retriever()` in `studybuddy/kb.py`.

\- Prevented duplicate indexing by checking whether the store is empty.

\- Tested semantic search using five questions.

\- Compared similarity search with k=2 and k=6.

\- Compared normal similarity search with MMR.



\## Five Question Test Results



| Question | Relevant Result |

|---|---|

| What is Artificial Intelligence and Machine Learning? | Yes |

| How can Excel data be imported into Power BI? | Yes |

| How do we create relationships between tables in Power BI? | Yes |

| What are the benefits of using Power BI for data analysis? | Yes |

| How can we create meaningful reports using Power BI? | Partially relevant |



Result: At least 4 out of 5 questions returned relevant passages.



\## Retrieval Comparison



\- Similarity k=2: Returned 2 closely matching chunks.

\- Similarity k=6: Returned 6 chunks with broader context.

\- MMR k=6: Returned 6 chunks with more diversity and less repetition.



\## Key Learning



A vector store saves document chunks and embeddings for efficient semantic search. Retrievers find relevant information based on meaning rather than relying only on exact keyword matches.



\## Project Files



\- `studybuddy/kb.py`

\- `daily/day10.md`

\- `chroma\_db/` (local database, excluded from GitHub)



\## Status



Day 10 completed successfully.

