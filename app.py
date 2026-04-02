import streamlit as st

from utils.session import init_session
from utils.file_handler import save_uploaded_files
from utils.document_loader import load_documents
from utils.text_splitter import split_documents
from utils.vectorstore import create_vectorstore
from utils.llm import load_llm
from utils.prompt import get_prompt

from langchain_classic.chains import ConversationalRetrievalChain

# -------------------------------
# 🔹 Session Setup
# -------------------------------
init_session()

# -------------------------------
# 🔹 UI
# -------------------------------
st.title("📄 AI Knowledge Assistant")
col1, col2 = st.columns([4, 2])  
with col2:
    st.write("Creator: Atharva Borawake")

uploaded_files = st.file_uploader(
    "Upload your documents",
    type=["pdf", "txt", "docx", "csv"],
    accept_multiple_files=True
)

# -------------------------------
# 🔹 Build RAG Pipeline ONCE
# -------------------------------
if uploaded_files :

    file_paths = save_uploaded_files(uploaded_files)
    documents = load_documents(file_paths)
    chunks = split_documents(documents)

    if "vectorstore" not in st.session_state:
        vectorstore = create_vectorstore(chunks)
        st.session_state.vectorstore = vectorstore
    else:
        st.session_state.vectorstore.add_documents(chunks)
        
    retriever = st.session_state.vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 4,
            "fetch_k": 20
        }
    )

    llm = load_llm()
    custom_prompt = get_prompt()

    if "conversation" not in st.session_state:
        st.session_state.conversation = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=retriever,
            memory=st.session_state.memory,
            return_source_documents=True,
            combine_docs_chain_kwargs={"prompt": custom_prompt},
            rephrase_question=False,
            verbose=False
        )
    else:
        st.session_state.conversation.retriever = retriever

# -------------------------------
# 🔹 Display Chat History
# -------------------------------
for chat in st.session_state.chat_history:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"])

# -------------------------------
# 🔹 Chat Input
# -------------------------------
query = st.chat_input("Ask your question...")

if query and "conversation" in st.session_state:

    st.chat_message("user").markdown(query)

    st.session_state.chat_history.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = st.session_state.conversation.invoke({
                "question": query
            })

            answer = response["answer"]
            source_docs = response["source_documents"]

            st.markdown(answer)

            if source_docs:
                st.markdown("### 📚 Sources")

                sources = set()
                for doc in source_docs:
                    sources.add(doc.metadata.get("source", "Unknown"))

                for src in sources:
                    st.markdown(f"- 📄 {src}")

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })