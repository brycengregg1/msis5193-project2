import streamlit as st
from pdfminer.high_level import extract_text
import docx2txt
from bs4 import BeautifulSoup
from langchain_ollama import ChatOllama

st.title("Input to AI")

question = st.text_input("Enter your question:")

files = st.file_uploader("Upload attachment:", accept_multiple_files=True)

if question:
    llm = ChatOllama(model="llama3.2:latest", temperature=0)
    st.title("AI Response:")

    if len(files) == 0:
        prompt = f"Answer the question based on the context below.\nContext: \nQuestion: {question}"
        ai_msg = llm.invoke(prompt)
        st.write(ai_msg.content)
    else:
        for file in files:
            context = ""
            filename = file.name.lower()
            if filename.endswith(".txt"):
                context = file.read().decode("utf-8")
            elif filename.endswith(".pdf"):
                context = extract_text(file)
            elif filename.endswith(".docx"):
                context = docx2txt.process(file)
            elif filename.endswith(".html") or filename.endswith(".htm"):
                soup = BeautifulSoup(file, "html.parser")
                context = soup.text

            prompt = f"Answer the question based on the context below.\nContext: {context}\nQuestion: {question}"
            ai_msg = llm.invoke(prompt)

            st.subheader(file.name)
            st.write(ai_msg.content)