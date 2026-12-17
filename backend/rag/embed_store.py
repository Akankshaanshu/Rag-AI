import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_texts(texts):
    vectors = model.encode(texts)
    arr = np.array(vectors, dtype="float32")
    print("\n" + "=" * 80)
    print("STEP 3 : EMBEDDINGS")
    print("=" * 80)

    print(f"Embedding Shape : {arr.shape}")

    print("First 10 Numbers")

    print(arr[0][:10])
    faiss.normalize_L2(arr)
    return arr


def build_and_save_index(chunks, index_path, meta_path):
    vectors = embed_texts(chunks)
    dim = vectors.shape[1]

    index = faiss.IndexFlatIP(dim)
    index.add(vectors)
    print("\n" + "=" * 80)
    print("STEP 4 : FAISS")
    print("=" * 80)

    print(f"Vectors Stored : {index.ntotal}")

    faiss.write_index(index, index_path)

    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump({"chunks": chunks}, f, ensure_ascii=False, indent=2)


def load_index(index_path, meta_path):
    index = faiss.read_index(index_path)

    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    return index, meta["chunks"]