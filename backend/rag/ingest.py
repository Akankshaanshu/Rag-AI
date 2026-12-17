import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
#from langchain_community.embeddings import OpenAIEmbeddings
from langchain_community.embeddings import HuggingFaceEmbeddings
#from langchain.embeddings import OpenAIEmbeddings



VECTOR_PATH = "../vectorstore"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "devops_knowledge.pdf")

def ingest():

    # 1 Load PDF
    loader = PyPDFLoader(DATA_PATH)
    documents = loader.load()

    # 2 Split text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    # 3 Convert to embeddings
    #embeddings = OpenAIEmbeddings()
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # 4 Store in vector DB
    db = Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory=VECTOR_PATH
    )

    db.persist()

    print("Vector database created successfully!")


if __name__ == "__main__":
    ingest()