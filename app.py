import streamlit as st
from main import generate_response,split_document,load_sample_chunks,extract_pdf_pages
from pathlib import Path

# @st.cache_data
# def get_chunks():
#     return load_sample_chunks()
#
# chunks = get_chunks()

total_chunks = []
st.title("Support Docs Assistant")
uploaded_files = st.file_uploader(
    "Upload support documents",
    type=["txt","pdf"],
    accept_multiple_files=True,
)


if uploaded_files:
    for uploaded_file in uploaded_files:
        ext = Path(uploaded_file.name).suffix.lower()
        source_name = uploaded_file.name
        document_text = ""
        if ext == ".txt":
            document_text = uploaded_file.getvalue().decode("utf-8")
            total_chunks.extend(split_document(document_text, source_name))
        elif ext == ".pdf":
            pdf_bytes = uploaded_file.getvalue()
            pages = extract_pdf_pages(pdf_bytes)
            for page in pages:
                page_number = page[0]
                document_text = page[1]
                total_chunks.extend(split_document(document_text, source_name,page_number))
        st.write(f"Loaded: {source_name}")
        st.write(f"Characters: {len(document_text)}")


if "messages" not in st.session_state:
    st.session_state.messages = []

# Redisplay earlier messages after Streamlit reruns the app
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask about your documents")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching your documents..."):
            answer = generate_response(question, total_chunks,st.session_state.messages)
        st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )









# st.write("Ask a question about the support policy.")
#
# question = st.text_input("Your question")
#
# if st.button("Ask"):
#     if question.strip():
#         st.write("Your question:", question)
#         response = generate_response(question,total_chunks)
#         st.write("Response:",response.content)
#     else:
#         st.warning("Please enter a question.")
