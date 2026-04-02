import os
import pandas as pd

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader
)
from langchain_core.documents import Document

def load_documents(file_paths):
    documents = []

    for file_path in file_paths:

        try:
            if file_path.endswith(".pdf"):
                loader = PyPDFLoader(file_path)
                docs = loader.load()

            elif file_path.endswith(".txt"):
                try:
                    loader = TextLoader(file_path, encoding="utf-8")
                    docs = loader.load()
                except:
                    loader = TextLoader(file_path, encoding="latin-1")
                    docs = loader.load()

            elif file_path.endswith(".docx"):
                loader = Docx2txtLoader(file_path)
                docs = loader.load()

            elif file_path.endswith(".csv"):
                df = pd.read_csv(file_path)

                docs = []

                for i, row in df.iterrows():

                    row_text = "Record:\n"

                    for col in df.columns:
                        value = row[col]
                        row_text += f"{col}: {value}\n"

                    docs.append(
                        Document(
                            page_content=row_text.strip(),
                            metadata={
                                "source": os.path.basename(file_path),
                                "row": i
                            }
                        )
                    )

            else:
                continue

            for doc in docs:
                doc.metadata["source"] = os.path.basename(file_path)

            documents.extend(docs)

        except Exception as e:
            print(f"Error loading {file_path}: {e}")
        
    return documents