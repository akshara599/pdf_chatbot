# PDF Chatbot using Gemini AI

A simple PDF Chatbot built with Python, Streamlit, LangChain, FAISS, Hugging Face Embeddings, and Google Gemini.

## Features

* Read PDF documents
* Split PDF into chunks
* Create vector embeddings
* Store embeddings using FAISS
* Retrieve relevant content from PDF
* Answer questions using Google Gemini AI
* Simple Streamlit user interface

## Tech Stack

* Python
* Streamlit
* LangChain
* FAISS
* Hugging Face Embeddings
* Google Gemini API

## Project Structure

```
pdf_chatBot/
│
├── main.py
├── notes.pdf
├── requirements.txt
├── README.md
```

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd pdf_chatBot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configure Gemini API Key

Replace the API key in `main.py` with your own Gemini API key.

```python
genai.configure(api_key="YOUR_GEMINI_API_KEY")
```

## Run the Application

```bash
python -m streamlit run main.py
```

Open:

```
http://localhost:8501
```

## How It Works

1. Reads PDF using PyPDF.
2. Splits text into chunks.
3. Creates embeddings using Hugging Face.
4. Stores vectors in FAISS.
5. Retrieves relevant chunks for user queries.
6. Sends context and question to Gemini AI.
7. Displays the answer in Streamlit.

## Future Improvements

* Upload PDF from UI
* Multiple PDF support
* Chat history
* Source citations
* Better retrieval using RAG

## Author

Akshara Kaushik
