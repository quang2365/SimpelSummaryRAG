import streamlit as st
import pdfplumber
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
st.header("My First Chat Bot")
with st.sidebar:
    st.title("Your Document")
    file = st.file_uploader("Upload a PDF file and start asking question", type="pdf")

# chunk content from pdf
if file is not None:
    # extract text from it
    with pdfplumber.open(file) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    #st.write(text)

    text_splitter = RecursiveCharacterTextSplitter(
        separators = ["\n\n","\n","."," ",""],
        chunk_size = 1000,
        chunk_overlap = 200
    )
    chunk = text_splitter.split_text(text)
    #st.write(chunk)
    #generating embeddings
    embedding = HuggingFaceEmbeddings(
        model_name = "sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': True}
    )
    #storage embedding in vector db

    vector_store = FAISS.from_texts(chunk,embedding)

    user_question = st.text_input("Enter your question")

    #generate answer
    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])
    
    retriever = vector_store.as_retriever(
        search_type='mmr',
        search_kwargs={"k": 4}
    )
    

    prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are a helpful assistant answering questions about a PDF document.

    Guidelines:
    1. Provide complete, well-explained answers using the context below.
    2. Include relevant details, numbers, and explanations to give a thorough response.
    3. If the context mentions related information, include it to give fuller picture.
    4. Only use information from the provided context - do not use outside knowledge.
    5. Summarize long information, ideally in bullets where needed.
    6. If the information is not in the context, say so politely.

    Context:
    {context}
    """),
    ("human", "{question}")
    ])
    
    llm = ChatGoogleGenerativeAI(
        model='gemini-2.5-flash',
        google_api_key=GEMINI_API_KEY,
        temperature=0.2,
        max_output_tokens=1000
    )
    
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    if user_question:
        response = chain.invoke(user_question)
        st.write(response)