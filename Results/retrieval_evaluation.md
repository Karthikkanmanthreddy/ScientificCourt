# ScientificCourt – Retrieval Evaluation Results

## Experiment 3: TF-IDF vs Semantic Retrieval

### 1. Objective

The objective of this experiment was to compare traditional keyword-based retrieval (TF-IDF) with semantic retrieval using Sentence Transformers.

Both approaches were evaluated using the SciFact scientific claims dataset.

### 2. Dataset

- Dataset: SciFact
- Scientific documents: 5,183
- Training claims: 809
- Claims with annotated evidence: 505
- Claims without annotated evidence: 304
- Total annotated evidence entries: 957

The evaluation used claims with available evidence annotations.

### 3. Evaluation Metrics

The following metrics were used:

- Precision@5
- Recall@5
- F1@5
- Mean Reciprocal Rank (MRR)

### 4. Results

| Metric | TF-IDF | Semantic Retrieval |
|---|---:|---:|
| Precision@5 | 0.182574 | 0.194455 |
| Recall@5 | 0.839439 | 0.887624 |
| F1@5 | 0.295529 | 0.313751 |
| MRR | 0.705314 | 0.779835 |

### 5. Observations

Semantic retrieval achieved better results across all four evaluation metrics.

The largest relative improvement was observed in Mean Reciprocal Rank, indicating that relevant evidence documents were generally ranked closer to the top.

Semantic retrieval also achieved higher precision and recall, suggesting improved evidence relevance.

### 6. Limitations

- The evaluation was conducted on the SciFact training split.
- The results measure document retrieval relevance, not final scientific claim verification accuracy.
- Both retrieval approaches use the same scientific corpus.
- Further evaluation on unseen claims is required.

### 7. Conclusion

The initial results indicate that Sentence Transformer-based semantic retrieval performs better than TF-IDF retrieval for this experiment.

Therefore, semantic retrieval will be considered the preferred retrieval component for the next stage of ScientificCourt development.

The next stage will focus on evidence verification, multi-agent reasoning, and evaluation on unseen claims.