# Support Docs Assistant

A local question-answering app for support documents: upload files, ask a question, get an answer that names the file, chunk and page it came from.

<!-- Screenshot: once you have taken one, replace this comment with the image, for example:
![An answer with its source citation](docs/answer-with-citation.png) -->
<img width="1917" height="906" alt="Screenshot 2026-12-16 223042" src="https://github.com/user-attachments/assets/af5ea694-06c7-486e-9440-e6cf67e9d11b" />


## What it does

- Upload one or more `.txt` or `.pdf` documents in the browser.
- Each document is split into chunks. Every chunk keeps its source filename and, for PDFs, its page number.
- A question is embedded together with up to two earlier questions from the conversation, so a follow-up question still retrieves the right context.
- The closest-matching chunks are retrieved, and the prompt asks the chat model to answer from those chunks only and to name the source, chunk number and page number.

Embedding and answering both run against the LM Studio server on your own machine.

## How it works

`main.py` holds the pipeline. `app.py` is the Streamlit front end.

1. `extract_pdf_pages(pdf_bytes)` reads a PDF with pypdf and returns a `(page_number, text)` pair for each page, skipping pages with no extractable text.
2. `split_document(text, source, page_number=None, chunk_size=500)` splits the text into fixed 500-word chunks and returns `DocumentChunk` objects carrying `source`, `text`, `chunk_number` and `page_number`.
3. `generate_embeddings(text)` sends a string to the `nomic-embed-text-v1.5` embedding model in LM Studio and returns its vector.
4. `find_top_chunks(question, chunks, conversation_history, top_k=3)` builds the search text from the last two earlier user questions plus the current one, embeds it, scores every chunk with `cosine_similarity`, and returns the top three.
5. `generate_response(question, chunks, conversation_history)` puts the conversation, the retrieved chunks and the question into one prompt that asks for an answer built only from those chunks, with the source, chunk number and page number named, then sends it to the chat model loaded in LM Studio.
6. `app.py` is the Streamlit page: file upload, chunking on upload, chat history kept in `st.session_state`, and `st.chat_input` for questions.

`sample_support_policy.txt` is a fictional support policy you can upload to try it.

## Setup

Requirements: Windows 11, Python 3.12, and LM Studio installed with its local server running.

1. In LM Studio, download the embedding model `nomic-embed-text-v1.5` and load any chat model (the code uses the active one, through `client.llm.model()`). Then start the local server.

2. In Command Prompt, in the project folder, create and activate a virtual environment:

   ```cmd
   py -3.12 -m venv .venv
   .venv\Scripts\activate.bat
   ```

3. Install the packages:

   ```cmd
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Start the app:

   ```cmd
   streamlit run app.py
   ```

5. Open the URL it prints, upload a document, and ask a question.

On macOS or Linux, replace step 2 with `python3 -m venv .venv` and `source .venv/bin/activate`.

## Current limitations

- Chunks are a fixed 500 words with no overlap, so a sentence split across a boundary loses context.
- Chunk embeddings are recomputed for every chunk on every question. That is fine for a few documents and slow for many.
- Retrieval is a plain Python cosine loop over all chunks, not an indexed vector store.
- Chunk numbers restart at 1 on each PDF page, so a citation is only unambiguous together with its page number.
- Citations are requested in the prompt. Nothing checks afterwards that the answer really used the chunks it names.
- No tests yet.

## Next steps

- Add overlap between chunks so context is not cut at chunk boundaries.
- Cache chunk embeddings so a new question only embeds the query.
- Add a small test set of questions with the chunk each one should retrieve, to measure retrieval quality.
