from langchain_classic.prompts import PromptTemplate

def get_prompt():
    return PromptTemplate(
        input_variables=["context", "question", "chat_history"],
        template="""
        You are an AI assistant answering questions based ONLY on the provided context.

        STRICT RULES:
        - Use ONLY the given context to answer
        - If multiple documents are present, choose the MOST relevant document
        - DO NOT mix information from different documents unless explicitly asked
        - Pay CLOSE attention to field names (e.g., Rating vs Number of Reviews)
        - If answer is not found, say "Not found in documents"
        - Be precise and factual

        Chat History:
        {chat_history}

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )