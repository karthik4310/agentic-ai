import os
import streamlit as st
from langchain_ollama import ChatOllama


llm = ChatOllama(model="gemma3:4b")

st.title("Ask anything")
question = st.text_input("Enter a question : ")


if question.strip():   
    response = llm.invoke(question)
    st.write(response.content)





