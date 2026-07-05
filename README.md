# NVIDIA NIM Demo

A RAG (Retrieval-Augmented Generation) demo built on NVIDIA NIM (NVIDIA Inference Microservices), using NVIDIA-hosted LLM and embedding endpoints via LangChain.

## What it does

- **`app1.py`** — Streamlit app that lets you ask questions over a set of US Census PDF reports (`us_census/`). It loads the PDFs, splits them into chunks, embeds them with `NVIDIAEmbeddings`, stores them in a FAISS vector store, and answers questions using `ChatNVIDIA` (`meta/llama-3.3-70b-instruct`) grounded in the retrieved context.
- **`app.py`** — Minimal script showing a direct chat completion call to the NVIDIA API using the OpenAI-compatible client.
- **`test_model.py`** — Lists the models available to your NVIDIA API key.

## Setup

1. Create a virtual environment and install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the project root with your NVIDIA API key:
   ```
   NVIDIA_API_KEY=your_key_here
   ```

## Running the RAG app

```
streamlit run app1.py
```

In the UI, click **"Documents Embedding"** to build the vector store from the PDFs in `us_census/`, then enter a question to get an answer grounded in those documents.
