from studybuddy.loaders import load_all
from studybuddy.chains import summarise_chain

# Load documents
docs = load_all("data")

# Select the text file
text = docs[1].page_content

# Generate summary
summary = summarise_chain.invoke({"text": text})

print("\nDOCUMENT SUMMARY:\n")
print(summary)