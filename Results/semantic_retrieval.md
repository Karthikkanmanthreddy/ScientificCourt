# ScientificCourt – Semantic Retrieval Experiment

## Experiment 2: Semantic Evidence Retrieval

### Objective
The objective of this experiment is to implement semantic retrieval using Sentence Transformers and compare its retrieval relevance with the TF-IDF baseline.

### Dataset
- Dataset: SciFact
- Total scientific documents: 5,183
- Model: all-MiniLM-L6-v2
- Library: Sentence Transformers
- Similarity metric: Cosine Similarity
- Number of retrieved documents: Top 5

### Test Claim

"Regular exercise improves cognitive performance and memory."

### Retrieved Documents

| Rank | Document ID | Document Title | Similarity Score |
|---|---|---|---|
| 1 | 2424794 | A neuroimaging investigation of the association between aerobic fitness, hippocampal volume, and memory performance in preadolescent children | 0.6192 |
| 2 | 50670403 | Are expert athletes 'expert' in the cognitive laboratory? A meta-analytic review of cognition and sport expertise | 0.5875 |
| 3 | 1642727 | Effect of physical activity on cognitive function in older adults at risk for Alzheimer disease: a randomized trial | 0.5813 |
| 4 | 17691617 | Effects of a High-Intensity Functional Exercise Program on Dependence in Activities of Daily Living and Balance in Older Adults with Dementia | 0.5765 |
| 5 | 2028532 | High-intensity functional exercise program and protein-enriched energy supplement for older persons dependent in activities of daily living: a randomised controlled trial | 0.5197 |

### Observations

- Semantic retrieval identified documents related to exercise, physical activity, cognition and memory.
- The first retrieved document directly connects aerobic fitness with hippocampal volume and memory performance.
- The third document is a randomized trial investigating physical activity and cognitive function.
- The system avoided retrieving unrelated immune-system memory in its top five results.

### Comparison with TF-IDF

The TF-IDF baseline retrieved some documents based on keyword overlap, including an unrelated document about T-cell memory.

Semantic retrieval identified more contextually relevant research for the tested claim.

### Limitations

- Semantic similarity does not establish whether a paper supports or refutes a scientific claim.
- Some retrieved documents address related topics without directly answering the complete claim.
- Similarity scores are not probabilities of scientific correctness.
- Evaluation across multiple claims is required before making general performance conclusions.

### Conclusion

The Sentence Transformers implementation successfully generated embeddings for all 5,183 SciFact documents and retrieved contextually relevant scientific literature.

The initial experiment suggests that semantic retrieval can improve evidence relevance compared with keyword-based retrieval.

### Next Step

Conduct systematic retrieval evaluation using SciFact claims and compare TF-IDF and semantic retrieval using Precision@K, Recall@K and other appropriate metrics.