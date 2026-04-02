# 📄 Personal AI Knowledge Assistant (RAG)

## 🚀 Overview
The **Personal AI Knowledge Assistant** is an AI-powered chatbot built using **Retrieval-Augmented Generation (RAG)**.

It allows users to upload multiple documents (PDF, DOCX, TXT, CSV) and ask questions in natural language. The system retrieves relevant information from the documents and generates accurate, context-aware answers using a Large Language Model (LLM).

---

## 🎯 Key Features
- 📂 Supports multiple document formats (PDF, DOCX, TXT, CSV)
- 💬 Chat-based interface using Streamlit
- 🧠 Context-aware responses using RAG
- 🔍 Semantic search with FAISS vector database
- 📚 Displays source references
- 🗂️ Maintains conversational memory

---

## 🧠 Tech Stack
- **Frontend:** Streamlit  
- **LLM:** FLAN-T5 (HuggingFace Transformers)  
- **Embeddings:** Sentence Transformers  
- **Vector Database:** FAISS  
- **Framework:** LangChain  
- **Language:** Python  

---

## 🏗️ Architecture

The system follows a Retrieval-Augmented Generation (RAG) pipeline:

1. Document Upload  
2. Text Extraction  
3. Text Chunking  
4. Embedding Generation  
5. Vector Storage (FAISS)  
6. Query Processing  
7. Context Retrieval  
8. Response Generation  

📌 Architecture Diagram:  
![Architecture Diagram](architecture/architecture.png)

---

## 📸 Screenshots

### 🔹 File Upload Interface
![Upload](screenshots/home_page.png)

### 🔹 Chat Interaction
![Chat](screenshots/converstion1.png)

### 🔹 Source References
![Sources](screenshots/demo_word_doc.png)

### 🔹 Source References
![Sources](screenshots/excel_data.png)

### 🔹 Source References
![Source](screenshots/text_demo_data.png)

---

## 📁 Project Structure


# AI Knowledge Assistant 🚀
A powerful RAG-based (Retrieval-Augmented Generation) system to chat with your documents, providing accurate answers with source citations.
---## 📂 Project Structure```text
ai-knowledge-assistant/
├── app.py                # Main Streamlit application
├── requirements.txt      # Project dependencies
├── README.md             # Documentation
├── utils/                # Logic modules
│   ├── session.py        # State management
│   ├── file_handler.py   # Document processing
│   ├── document_loader.py 
│   ├── text_splitter.py  # Text chunking logic
│   ├── vectorstore.py    # FAISS implementation
│   ├── llm.py            # Model integration
│   └── prompt.py         # Prompt engineering
├── temp_files/           # Local file storage
├── screenshots/          # UI previews
└── architecture/         # System diagrams

------------------------------
## ⚙️ Installation & Setup## 1. Clone the Repository

git clone <your-repo-link>
cd ai-knowledge-assistant

## 2. Create & Activate Virtual Environment

#Create
python -m venv venv
Activate (Windows)
venv\Scripts\activate      
Activate (Mac/Linux)
source venv/bin/activate   

## 3. Install Dependencies

pip install -r requirements.txt

## 4. Run the Application

streamlit run app.py

📍 Access the app at: http://localhost:8501
------------------------------
## 🔄 Workflow

* Ingestion: User Uploads Documents → Text Processing → Chunking.
* Storage: Embeddings Generation → FAISS Vector Store.
* Retrieval: User Query → Vector Search → Contextual Retrieval.
* Generation: LLM Processing → Final Answer + Source Attribution.

------------------------------
## 📊 Evaluation Metrics

* Retrieval Accuracy: Precision of relevant chunk selection.
* Response Quality: Fact-based correctness and clarity.
* Hallucination Rate: Success in minimizing fabricated answers.
* Latency: End-to-end response time.
* User Experience: Interface intuitiveness and ease of use.

------------------------------
## 💼 Business Use Cases

* 🏢 Enterprise: Centralized internal knowledge management.
* 💬 Support: Automated customer service from help docs.
* ⚖️ Legal: Efficient analysis of complex legal contracts.
* 🏥 Healthcare: Quick reference for medical research and records.
* 🎓 Education: Personalized AI-tutors for learning materials.

------------------------------
## ⚠️ Limitations & Future Scope## Current Limitations

* Performance is highly dependent on document quality.
* Bounded by the LLM's maximum context window.
* Complex, multi-step queries may require further refinement.

## 🔮 Future Improvements

* Integration with advanced models (GPT-4 / Mistral).
* Metadata-based document filtering.
* Cloud deployment & User Authentication.

------------------------------
## 👨‍💻 Creator
Atharva Borawake
