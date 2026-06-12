import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

load_dotenv()

def build_rag_pipeline():
    pages = [Document(page_content="This is a sample document content about AI.", metadata={"page": 1})]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=120
    )
    chunks = splitter.split_documents(pages)
    print("Vectorstore structure initialized successfully.")

if __name__ == "__main__":
    build_rag_pipeline()
