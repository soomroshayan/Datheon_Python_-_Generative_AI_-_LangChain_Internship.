
from dotenv import load_dotenv
load_dotenv()

import streamlit as st

from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_chroma import Chroma


# LLM
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


# PDF Loader
loader = PyPDFLoader(
    file_path="data/TechMart_Customer_Support_Guidebook.pdf"
)

docs = loader.load()


# Text Splitting
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

splitted_doc = splitter.split_documents(docs)


# Embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)


# Vector Store
@st.cache_resource
def get_vector_store():
    return Chroma.from_documents(
        documents=splitted_doc,
        embedding=embeddings,
        persist_directory="data/store_db"
    )


store = get_vector_store()


# Prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are Alex, the official AI customer support assistant
for TechMart, an online electronics store.

Ground your answers strictly in the context below:

<context>
{context}
</context>

Guidelines:
- Answer concisely, clearly, and politely.
- Only provide information found in the context.
- Never guess or invent details.
- If information is missing, say:
  "I don't know based on the available TechMart information."
- Use conversation history for follow-up questions.
"""
    ),
    ("user", "{query}")
])


# Streamlit UI
st.title("TechMart - AI Document Assistant")

if "history" not in st.session_state:
    st.session_state.history = []


# Display Chat History
for chat in st.session_state.history:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"])


# User Input
query = st.chat_input("Ask anything about TechMart...")

if query:

    st.session_state.history.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.markdown(query)

    # Retrieve Relevant Documents
    search = store.similarity_search(query, k=3)

    context = "\n\n".join(
        doc.page_content for doc in search
    )

    # Generate Response
    with st.chat_message("assistant"):

        response_placeholder = st.empty()
        message = ""

        messages = prompt.format_messages(
            query=query,
            context=context
        )

        for chunk in llm.stream(messages):
            message += chunk.text or ""
            response_placeholder.markdown(message + "▌")

        response_placeholder.markdown(message)

        # Source Pages
        pages = sorted(set(
            doc.metadata.get("page", 0) + 1
            for doc in search
        ))

        st.caption(
            "Source pages: " + ", ".join(map(str, pages))
        )

    st.session_state.history.append({
        "role": "assistant",
        "content": message
    })
