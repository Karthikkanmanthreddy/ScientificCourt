import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CORPUS_PATH = PROJECT_ROOT / "Dataset" / "data" / "corpus.jsonl"

# Load embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

print("Loading Sentence Transformer model...")
model = SentenceTransformer(MODEL_NAME)


def load_corpus():
    documents = []

    print("Loading scientific corpus...")

    with open(CORPUS_PATH, "r", encoding="utf-8") as file:
        for line in file:
            doc = json.loads(line)

            abstract = doc.get("abstract", [])

            if isinstance(abstract, list):
                abstract = " ".join(abstract)

            text = doc.get("title", "") + " " + abstract

            documents.append({
                "doc_id": doc["doc_id"],
                "title": doc.get("title", "No title"),
                "text": text
            })

    print(f"Loaded {len(documents)} scientific documents.")

    return documents


def build_embeddings(documents):
    print("Generating document embeddings...")

    texts = [doc["text"] for doc in documents]

    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    print("Embeddings generated successfully!")

    return embeddings


def retrieve_evidence(query, documents, embeddings, top_k=5):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores = cosine_similarity(
        query_embedding,
        embeddings
    )[0]

    top_indices = np.argsort(scores)[::-1][:top_k]

    print("\nTop Retrieved Scientific Evidence")
    print("=" * 70)

    for rank, index in enumerate(top_indices, start=1):

        doc = documents[index]

        print(f"\nRank: {rank}")
        print(f"Document ID: {doc['doc_id']}")
        print(f"Title: {doc['title']}")
        print(f"Similarity Score: {scores[index]:.4f}")
        print(f"Text: {doc['text'][:500]}...")


if __name__ == "__main__":

    documents = load_corpus()

    embeddings = build_embeddings(documents)

    print("\nSemantic Retrieval System Ready!")

    while True:

        query = input(
            "\nEnter a scientific claim (or type 'exit'): "
        )

        if query.lower() == "exit":
            print("Exiting semantic retrieval system.")
            break

        retrieve_evidence(
            query,
            documents,
            embeddings,
            top_k=5
        )
