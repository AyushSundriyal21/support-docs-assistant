# Support Docs Assistant

A local document question-answering app built with Streamlit. Upload text or PDF documents, retrieve relevant chunks with embedding similarity, and ask a local language model questions about the uploaded content. LM Studio provides the embedding and chat models.

## Current features

- Upload multiple `.txt` and `.pdf` documents.
- Split document text into chunks and keep each chunk's source filename.
- Preserve PDF page numbers on chunks extracted from PDFs.
- Embed the question and document chunks, then rank chunks with cosine similarity.
- Include up to two earlier user questions when forming the retrieval query, to help with follow-up questions.
- Show a chat interface with the conversation history.
- Ask the local LM Studio chat model to answer from retrieved chunks and cite their sources.

## Requirements

- Windows 11
- Python 3.12
- LM Studio installed, with its local server running
- The embedding model `nomic-embed-text-v1.5` available in LM Studio
- A chat model loaded in LM Studio

The code selects the active/default chat model with `client.llm.model()`.

## Setup using Command Prompt

Open **Command Prompt** in the project folder. Create a virtual environment if you have not already created one:

```cmd
py -3.12 -m venv .venv
```

Activate the environment:

```cmd
.venv\Scripts\activate.bat
```

Install the packages:

```cmd
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Start the app

1. Open LM Studio and start its local server. Make sure the embedding model and a chat model are available.
2. In Command Prompt, from the project folder with the virtual environment active, run:

   ```cmd
   streamlit run app.py
   ```

3. Open the local URL shown in the terminal.
4. Upload one or more `.txt` or `.pdf` documents and ask a question.

When you open a new Command Prompt later, activate the environment again before starting the app.

## Project files

- `app.py` — Streamlit page, document upload, and chat history.
- `main.py` — PDF text extraction, chunking, embeddings, retrieval, and response generation.
- `lmstudio_connection.py` — standalone LM Studio connection check.
- `sample_support_policy.txt` — sample policy document.
- `requirements.txt` — Python packages required by the current code.

## Notes

- Document text and questions are processed by the local LM Studio server configured on your computer.
- The current Python code calls `load_dotenv()`, but the active LM Studio workflow does not require a Gemini API key. The old Gemini-related comments are inactive.
- Keep private documents and credentials out of Git. Do not commit `.env` files or API keys.
