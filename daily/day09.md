\# Day 9 – Split Text and Turn It Into Embeddings



\*\*Date:\*\* 29/12/2026



\## 1. What I Learned



\- Why document splitting is important in Retrieval-Augmented Generation (RAG).

\- How `RecursiveCharacterTextSplitter` splits documents into smaller chunks.

\- How chunk size and overlap affect document splitting.

\- What embeddings are and how they represent text as numerical vectors.

\- How cosine similarity measures the similarity between two sentences.

\- How to generate free local embeddings using Hugging Face.



\## 2. Chunk Size Comparison



Tested three different chunk sizes using my documents.



| Chunk Size | Total Chunks |

|---|---:|

| 300 | 174 |

| 1000 | 32 |

| 2000 | 23 |



\*\*Chosen configuration:\*\* 1000 characters with 200 overlap.



\*\*Reason:\*\* It provides a good balance between preserving context and creating manageable chunks for document retrieval.



\## 3. Embedding Model



Used the Hugging Face model:



`sentence-transformers/all-MiniLM-L6-v2`



\- Total sentences tested: 6

\- Embedding dimensions: 384

\- Each sentence was converted into a numerical vector.



\## 4. Cosine Similarity Results



| Sentence Pair | Similarity Score |

|---|---:|

| 1 vs 2 | 0.7481 |

| 1 vs 3 | 0.0992 |

| 1 vs 4 | 0.2784 |

| 1 vs 5 | 0.2925 |

| 1 vs 6 | 0.0882 |

| 2 vs 3 | 0.0643 |

| 2 vs 4 | 0.3392 |

| 2 vs 5 | 0.2424 |

| 2 vs 6 | 0.0636 |

| 3 vs 4 | 0.0959 |

| 3 vs 5 | 0.1387 |

| 3 vs 6 | 0.3976 |

| 4 vs 5 | 0.4927 |

| 4 vs 6 | 0.1309 |

| 5 vs 6 | 0.1167 |



\## 5. Surprising Observation



The highest similarity score was 0.7481 between:



\- Python is a programming language.

\- Python is used for data science.



Both sentences discuss Python, so the embedding model identified their semantic relationship.



\## 6. Project Implementation



Created `studybuddy/kb.py` with two functions:



\- `split\_docs(docs)` – splits documents into smaller chunks.

\- `get\_embeddings()` – loads the Hugging Face embedding model.



\## 7. Testing Results



| Test | Result |

|---|---:|

| Total documents loaded | 23 |

| Total chunks created | 32 |

| Embeddings generated | 2 |

| Embedding dimensions | 384 |



All tests completed successfully.



\## 8. Conclusion



Today I learned how to split documents into manageable chunks and convert text into numerical embeddings. I also explored cosine similarity to understand how machines compare the meaning of sentences.



These concepts will help build the document retrieval functionality in my StudyBuddy AI Agent.

