from fastapi import FastAPI, UploadFile, File
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain
import os
import tempfile

os.environ["GOOGLE_API_KEY"] = ""
os.environ["GROQ_API_KEY"] = ""

def handle_traning(file_path):
    global vectorstore, qa_chain
    
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vectorstore = Chroma.from_documents(documents, embeddings)
    
    test = "test"
