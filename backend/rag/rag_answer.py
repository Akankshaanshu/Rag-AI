import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from langchain_community.llms import Ollama

# ✅ Embedding model (same as embed_store)
embed_model = SentenceTransformer("all-MiniLM-L6-v2")

# ✅ Local LLM
llm = Ollama(
    model="phi",
    base_url="http://host.docker.internal:11434"
)


def embed_query(query: str):
    vec = embed_model.encode([query])
    arr = np.array(vec, dtype="float32")
    faiss.normalize_L2(arr)
    return arr


# def retrieve(query, index, chunks, k=4):
#     qvec = embed_query(query)
#     _, ids = index.search(qvec, k)

#     results = []
#     for i in ids[0]:
#         if i != -1:
#             results.append(chunks[i])

#     return results

def retrieve(query, index, chunks, k=4):

    print("\n" + "=" * 80)
    print("STEP 5 : USER QUESTION")
    print("=" * 80)

    print(query)

    qvec = embed_query(query)

    print("\nEmbedding Dimension")

    print(qvec.shape)

    scores, ids = index.search(qvec, k)

    results = []

    print("\nRetrieved Chunks\n")

    for score, idx in zip(scores[0], ids[0]):

        print("=" * 60)

        print(f"Similarity : {score}")

        print(f"Chunk ID : {idx}")

        print(chunks[idx][:500])

        results.append(chunks[idx])

    return results


def generate_answer(user_question, retrieved_chunks):
    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
You are a helpful DevOps assistant.

Answer ONLY from the provided context.
If the answer is not in the context, say:
"I don't have enough information."

Context:
{context}

Question:
{user_question}
"""
    print("\n" + "=" * 80)
    print("STEP 6 : PROMPT")
    print("=" * 80)
    print(prompt)

    response = llm.invoke(prompt)
    
    print("\n" + "=" * 80)
    print("STEP 7 : RESPONSE")
    print("=" * 80)

    print(response)
    
    return response