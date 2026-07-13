# 🩺 Medical RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot designed to answer medical questions using trusted medical documents. The system extracts information from PDFs, creates vector embeddings, stores them in a vector database, retrieves relevant context, and generates accurate responses using Large Language Models (LLMs).

## 🚀 Features

- 📄 Medical PDF document ingestion

# 🩺 Medical RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot designed to answer medical questions using trusted medical documents. The system extracts information from PDFs, creates vector embeddings, stores them in a vector database, retrieves relevant context, and generates accurate responses using Large Language Models (LLMs).

## 🚀 Features

- 📄 Medical PDF document ingestion

- 🔍 Intelligent document chunking using Docling Hybrid Chunker

- 🧠 Semantic search with vector embeddings

- 📚 Retrieval-Augmented Generation (RAG)

- ⚡ Fast similarity search using LanceDB or Pinecone

- 🤖 LLM-powered question answering

- 🔄 Easily scalable for new medical datasets

- ☁️ Cloud deployment ready (AWS/Docker)

---

## 🏗️ Architecture

```
Medical PDFs
	│
	▼
Document Extraction (Docling)
	│
	▼
Hybrid Chunking
	│
	▼
OpenAI Embeddings
	│
	▼
Vector Database
(LanceDB / Pinecone)
	│
	▼
Retriever
	│
	▼
Relevant Context
	│
	▼
LLM (GPT)
	│
	▼
Final Answer
```


## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Document Parsing | Docling |
| OCR | RapidOCR |
| Chunking | Hybrid Chunker |
| Embeddings | OpenAI text-embedding-3-small |
| Vector Database | LanceDB / Pinecone |
| LLM | GPT Models |
| Backend | Python |
| Deployment | Docker, AWS |

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/medical-rag-chatbot.git

cd medical-rag-chatbot
```

### Create Virtual Environment

```bash
python -m venv .venv

source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```text
OPENAI_API_KEY=your_openai_api_key

PINECONE_API_KEY=your_pinecone_api_key

PINECONE_ENVIRONMENT=your_environment
```

---

## 📄 Step 1: Extract Medical Documents

```bash
python extraction.py
```

Output:

```text
combined_output.json
```

---

## ✂️ Step 2: Chunk Documents

```bash
python chunking.py
```

Output:

```text
chunks.json
```

---

## 🧠 Step 3: Generate Embeddings

```bash
python embeddings.py
```

This step:

- Creates embeddings using OpenAI

- Stores vectors in LanceDB or Pinecone

---

## 💬 Step 4: Run Chatbot

```bash
python llm.py
```

Example:

```text
Question:
What medication reduces fever?

Answer:
Acetaminophen (Paracetamol) is commonly used to reduce fever...
```

---

## 🔍 Retrieval Workflow

1. User asks a question.

2. Query is converted into an embedding.

3. Vector database performs similarity search.

4. Top relevant chunks are retrieved.

5. Retrieved context is sent to GPT.

6. GPT generates a grounded response.

---

## 🐳 Docker Deployment

Build Image:

```bash
docker build -t medical-rag-chatbot .
```

Run Container:

```bash
docker run -p 8000:8000 medical-rag-chatbot
```

---

## ☁️ AWS Deployment

Possible deployment options:

- Amazon EC2

- Amazon ECS

- AWS Fargate

- AWS Lambda + API Gateway

- Pinecone Managed Vector Database

Production architecture:

```
User
 │
 ▼
FastAPI
 │
 ▼
Retriever
 │
 ▼
Pinecone
 │
 ▼
OpenAI GPT
```



## ⚠️ Disclaimer

This project is intended for educational and research purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment.

---

## 👨‍💻 Author

**M.SASIDHAR**

- LinkedIn:"https://www.linkedin.com/in/sasidhar-meegada-6b43852a7/"

---

### ⭐ If you found this project useful, consider starring the repository. keep this as readme file
```
