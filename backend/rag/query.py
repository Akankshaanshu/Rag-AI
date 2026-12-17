import os
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VECTOR_PATH = os.path.join(BASE_DIR, "vectorstore")

def run():

    # Embeddings
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # Load DB
    db = Chroma(
        persist_directory=VECTOR_PATH,
        embedding_function=embeddings
    )

    # Local LLM
    pipe = pipeline(
        "text-generation",
        model="google/flan-t5-base",
        max_length=512
    )

    llm = HuggingFacePipeline(pipeline=pipe)

    # RAG Chain
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=db.as_retriever()
    )

    while True:
        query = input("\nAsk: ")

        if query.lower() == "exit":
            break

        result = qa.run(query)
        print("\nAnswer:", result)


if __name__ == "__main__":
    run()