# Python, Generative AI & LangChain Internship

This repository contains my projects and practical tasks completed during the **Python, Generative AI & LangChain Internship**.

The projects focus on Python development, Large Language Models (LLMs), LangChain, Retrieval-Augmented Generation (RAG), vector databases, and interactive AI applications.

## Projects

### Task 01 — Structured JSON Extractor
- Extracts structured information from unstructured text.
- Uses LLM APIs to process and structure data.
- Focuses on validated JSON output.
- Supports resume or invoice data extraction.

### Task 02 — Document Q&A Assistant with RAG
- Loads and processes PDF documents.
- Splits documents into smaller text chunks.
- Generates embeddings using Google Generative AI.
- Stores and retrieves document embeddings using ChromaDB.
- Answers questions based on the provided document context.

### Task 04 — Interactive AI Chatbot with Streamlit
- Provides an interactive web-based AI chat interface.
- Uses Streamlit chat components.
- Maintains conversation history using session state.
- Integrates an AI agent with conversational memory.

## Technologies Used

- Python
- Streamlit
- LangChain
- Google Gemini
- Groq
- ChromaDB
- Vector Embeddings
- Pydantic
- dotenv

## Project Structure

```text
Datheon_Python_+_Generative_AI_&_LangChain_Internship/
│
├── task-01-structured-json-extractor/
│   └── extractor.py
│
├── task-02-document-rag-assistant/
│   ├── data/
│   └── app.py
│
├── task-04-streamlit-ai-chatbot/
│   └── app.py
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/soomroshayan/Datheon_Python_-_Generative_AI_-_LangChain_Internship.git
```

2. Navigate to the project directory:

```bash
cd Datheon_Python_+_Generative_AI_+_LangChain_Internship
```

3. Create and activate a virtual environment:

```bash
python -m venv .venv
```

```bash
.venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Configure the required API keys in your `.env` file.

6. Run the relevant application:

```bash
streamlit run task-02-document-rag-assistant/app.py
```

Or:

```bash
streamlit run task-04-streamlit-ai-chatbot/app.py
```

## Author

**Shayan Ali Soomro**

GitHub: [soomroshayan](https://github.com/soomroshayan)

LinkedIn: [Shayan Ali](https://www.linkedin.com/in/shayan-rafique-525723430/)

---

*Learning, building, and improving through practical Generative AI projects.*
