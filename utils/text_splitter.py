from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=80
    )

    final_docs = []

    for doc in documents:
        if "row" in doc.metadata:
            final_docs.append(doc)
        else:
            chunks = text_splitter.split_documents([doc])
            final_docs.extend(chunks)

    return final_docs