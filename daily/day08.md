\# Day 8 - Document Loading and Summarization



\## What I Learned

\- Loaded PDF documents using PyPDFLoader.

\- Loaded text files using TextLoader.

\- Loaded web pages using WebBaseLoader.

\- Learned about LangChain Document objects and metadata.

\- Understood Stuff and Map-Reduce summarization.



\## Project Work

\- Created loaders.py to load PDF and TXT files from the data folder.

\- Loaded 23 document pages/files successfully.

\- Created summarise\_chain in chains.py.

\- Tested summarization using my notes and a web page.



\## Stuff vs Map-Reduce



\### Stuff Summarization

\- Sends all selected document text in one prompt.

\- Simple and fast for small documents.

\- Can exceed the model's context limit with large documents.



\### Map-Reduce Summarization

\- Splits documents into smaller chunks.

\- Summarizes each chunk separately (Map).

\- Combines the summaries into one final summary (Reduce).

\- Useful for larger documents.



\## Comparison



| Feature | Stuff | Map-Reduce |

|---|---|---|

| Processing | One prompt | Multiple steps |

| Speed | Faster for small documents | Usually slower |

| Large documents | Context limit may be reached | Handles larger documents |

| Completeness | Depends on input size | Can cover multiple chunks |



\## Result

Successfully tested both Stuff and Map-Reduce summarization using LangChain.



\## Status

Day 8 document loading and summarization practice completed.

