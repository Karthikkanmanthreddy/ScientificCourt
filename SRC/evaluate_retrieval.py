import json
import numpy as np
import pandas as pd

from pathlib import Path
from collections import defaultdict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

CORPUS_PATH = ROOT / "Dataset" / "data" / "corpus.jsonl"
CLAIMS_PATH = ROOT / "Dataset" / "data" / "claims_train.jsonl"

RESULTS_PATH = ROOT / "Results"
RESULTS_PATH.mkdir(exist_ok=True)


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

def load_jsonl(path):
    records = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            records.append(json.loads(line))

    return records


print("Loading SciFact dataset...")

corpus = load_jsonl(CORPUS_PATH)
claims = load_jsonl(CLAIMS_PATH)

documents = []
doc_ids = []

for doc in corpus:

    abstract = doc.get("abstract", [])

    if isinstance(abstract, list):
        abstract = " ".join(abstract)

    text = doc.get("title", "") + " " + abstract

    documents.append(text)
    doc_ids.append(doc["doc_id"])

print("Documents loaded:", len(documents))
print("Claims loaded:", len(claims))


# --------------------------------------------------
# 3. EXTRACT GROUND-TRUTH EVIDENCE
# --------------------------------------------------

evaluation_data = []

for claim in claims:

    evidence = claim.get("evidence", {})

    relevant_ids = set()

    for doc_id, annotations in evidence.items():

        if annotations:
            relevant_ids.add(int(doc_id))

    if relevant_ids:

        evaluation_data.append({
            "claim": claim["claim"],
            "relevant_ids": relevant_ids
        })

print("Claims selected for evaluation:", len(evaluation_data))


# --------------------------------------------------
# 4. BUILD TF-IDF INDEX
# --------------------------------------------------

print("\nBuilding TF-IDF index...")

tfidf = TfidfVectorizer(
    stop_words="english",
    max_features=100000
)

tfidf_matrix = tfidf.fit_transform(documents)

print("TF-IDF index ready!")


# --------------------------------------------------
# 5. BUILD SEMANTIC INDEX
# --------------------------------------------------

print("\nLoading Sentence Transformer model...")

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

print("Generating document embeddings...")

embeddings = model.encode(
    documents,
    batch_size=32,
    show_progress_bar=True,
    convert_to_numpy=True,
    normalize_embeddings=True
)

print("Semantic index ready!")


# --------------------------------------------------
# 6. RETRIEVAL FUNCTIONS
# --------------------------------------------------

def retrieve_tfidf(query, top_k=5):

    query_vector = tfidf.transform([query])

    scores = cosine_similarity(
        query_vector,
        tfidf_matrix
    )[0]

    indices = np.argsort(scores)[::-1][:top_k]

    return [doc_ids[i] for i in indices]


def retrieve_semantic(query, top_k=5):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores = cosine_similarity(
        query_embedding,
        embeddings
    )[0]

    indices = np.argsort(scores)[::-1][:top_k]

    return [doc_ids[i] for i in indices]


# --------------------------------------------------
# 7. EVALUATION METRICS
# --------------------------------------------------

def calculate_metrics(retrieved, relevant, k=5):

    retrieved = retrieved[:k]

    hits = [
        doc_id for doc_id in retrieved
        if doc_id in relevant
    ]

    precision = len(hits) / k

    recall = len(hits) / len(relevant) if relevant else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall > 0 else 0
    )

    reciprocal_rank = 0

    for rank, doc_id in enumerate(retrieved, start=1):

        if doc_id in relevant:
            reciprocal_rank = 1 / rank
            break

    return precision, recall, f1, reciprocal_rank


# --------------------------------------------------
# 8. RUN EVALUATION
# --------------------------------------------------

results = defaultdict(list)

print("\nStarting retrieval evaluation...")

for index, item in enumerate(evaluation_data):

    query = item["claim"]
    relevant = item["relevant_ids"]

    tfidf_results = retrieve_tfidf(query)
    semantic_results = retrieve_semantic(query)

    for method, retrieved in [
        ("TF-IDF", tfidf_results),
        ("Semantic", semantic_results)
    ]:

        metrics = calculate_metrics(
            retrieved,
            relevant
        )

        results[method].append(metrics)

    if (index + 1) % 50 == 0:
        print(f"Evaluated {index + 1} claims")


# --------------------------------------------------
# 9. GENERATE COMPARISON
# --------------------------------------------------

summary = []

for method, scores in results.items():

    scores = np.array(scores)

    summary.append({
        "Method": method,
        "Precision@5": scores[:, 0].mean(),
        "Recall@5": scores[:, 1].mean(),
        "F1@5": scores[:, 2].mean(),
        "MRR": scores[:, 3].mean()
    })


comparison = pd.DataFrame(summary)

print("\nFINAL RETRIEVAL COMPARISON")
print("=" * 65)

print(comparison.to_string(index=False))


# --------------------------------------------------
# 10. SAVE RESULTS
# --------------------------------------------------

output_path = RESULTS_PATH / "retrieval_comparison.csv"

comparison.to_csv(output_path, index=False)

print("\nEvaluation completed!")
print("Results saved to:", output_path)