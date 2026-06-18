import streamlit as st
from dotenv import load_dotenv
import os
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import google.generativeai as genai

# =========================
# Load PDF
# =========================

reader = PdfReader("notes.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text


# =========================
# Split into Chunks
# =========================

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_text(text)


# =========================
# Embeddings
# =========================

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# =========================
# Create FAISS Vector Store
# =========================

db = FAISS.from_texts(chunks, embeddings)



# =========================
# Streamlit UI
# =========================
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")
st.set_page_config(page_title="PDF Chatbot")

st.title("📄 PDF Chatbot")

question = st.text_input("Ask a question from the PDF")

if question:

    docs = db.similarity_search(question, k=3)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are a PDF assistant.

Answer the question only from the context below.

If the answer is not present in the context, reply:
"I could not find the answer in the PDF."

Context:
{context}

Question:
{question}
"""

    response = model.generate_content(prompt)

    answer = response.text
    st.subheader("Answer")
    st.write(answer)
