gold queries: 102 (10 confusable, 60 detail, 12 mixed, 20 vague); chunks: 9329; model: nvidia/nemotron-3.5-embed-1b

| config | kind | R@1 | R@5 | R@10 | MRR@10 | nDCG@10 | local ms/query |
|---|---|---|---|---|---|---|---|
| BM25 bigram | all | 0.93 | 0.95 | 0.98 | 0.941 | 0.950 | 5 |
| BM25 bigram | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| BM25 bigram | detail | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| BM25 bigram | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| BM25 bigram | vague | 0.65 | 0.75 | 0.90 | 0.701 | 0.747 |  |
| BM25 jieba | all | 0.92 | 0.97 | 0.97 | 0.935 | 0.944 | 7 |
| BM25 jieba | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| BM25 jieba | detail | 0.98 | 1.00 | 1.00 | 0.989 | 0.992 |  |
| BM25 jieba | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| BM25 jieba | vague | 0.65 | 0.85 | 0.85 | 0.703 | 0.739 |  |
| Dense only | all | 0.86 | 0.96 | 0.98 | 0.907 | 0.925 | 5 |
| Dense only | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Dense only | detail | 0.87 | 0.97 | 0.98 | 0.909 | 0.927 |  |
| Dense only | mixed | 0.83 | 0.92 | 1.00 | 0.883 | 0.910 |  |
| Dense only | vague | 0.80 | 0.95 | 0.95 | 0.867 | 0.888 |  |
| Hybrid 70/30 | all | 0.96 | 1.00 | 1.00 | 0.976 | 0.982 | 7 |
| Hybrid 70/30 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 | detail | 0.95 | 1.00 | 1.00 | 0.972 | 0.979 |  |
| Hybrid 70/30 | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 | vague | 0.95 | 1.00 | 1.00 | 0.960 | 0.969 |  |
| Hybrid 70/30 (jieba) | all | 0.96 | 0.99 | 1.00 | 0.974 | 0.980 | 8 |
| Hybrid 70/30 (jieba) | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 (jieba) | detail | 0.95 | 1.00 | 1.00 | 0.971 | 0.978 |  |
| Hybrid 70/30 (jieba) | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 (jieba) | vague | 0.95 | 0.95 | 1.00 | 0.955 | 0.964 |  |
| RRF k=60 | all | 0.93 | 0.99 | 1.00 | 0.959 | 0.969 | 6 |
| RRF k=60 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| RRF k=60 | detail | 0.95 | 0.98 | 1.00 | 0.967 | 0.975 |  |
| RRF k=60 | mixed | 0.92 | 1.00 | 1.00 | 0.944 | 0.958 |  |
| RRF k=60 | vague | 0.85 | 1.00 | 1.00 | 0.925 | 0.945 |  |
| Dense + rerank | all | 0.99 | 0.99 | 0.99 | 0.990 | 0.990 | 1738 |
| Dense + rerank | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Dense + rerank | detail | 0.98 | 0.98 | 0.98 | 0.983 | 0.983 |  |
| Dense + rerank | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Dense + rerank | vague | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 + rerank | all | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 | 1666 |
| Hybrid 70/30 + rerank | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 + rerank | detail | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 + rerank | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 + rerank | vague | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| RRF + rerank | all | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 | 1681 |
| RRF + rerank | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| RRF + rerank | detail | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| RRF + rerank | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| RRF + rerank | vague | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.0 | all | 0.93 | 0.95 | 0.98 | 0.941 | 0.950 | 7 |
| Hybrid dense=0.0 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.0 | detail | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.0 | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.0 | vague | 0.65 | 0.75 | 0.90 | 0.701 | 0.747 |  |
| Hybrid dense=0.2 | all | 0.93 | 0.98 | 0.98 | 0.946 | 0.955 | 7 |
| Hybrid dense=0.2 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.2 | detail | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.2 | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.2 | vague | 0.65 | 0.90 | 0.90 | 0.727 | 0.769 |  |
| Hybrid dense=0.4 | all | 0.95 | 0.98 | 0.98 | 0.962 | 0.967 | 6 |
| Hybrid dense=0.4 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.4 | detail | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.4 | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.4 | vague | 0.75 | 0.90 | 0.90 | 0.808 | 0.832 |  |
| Hybrid dense=0.5 | all | 0.97 | 0.98 | 0.99 | 0.975 | 0.979 | 5 |
| Hybrid dense=0.5 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.5 | detail | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.5 | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.5 | vague | 0.85 | 0.90 | 0.95 | 0.874 | 0.892 |  |
| Hybrid dense=0.6 | all | 0.97 | 1.00 | 1.00 | 0.982 | 0.987 | 5 |
| Hybrid dense=0.6 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.6 | detail | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.6 | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.6 | vague | 0.85 | 1.00 | 1.00 | 0.908 | 0.932 |  |
| Hybrid dense=0.8 | all | 0.93 | 0.99 | 0.99 | 0.956 | 0.965 | 5 |
| Hybrid dense=0.8 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.8 | detail | 0.90 | 1.00 | 1.00 | 0.942 | 0.956 |  |
| Hybrid dense=0.8 | mixed | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.8 | vague | 0.95 | 0.95 | 0.95 | 0.950 | 0.950 |  |
| Hybrid dense=0.9 | all | 0.89 | 0.98 | 0.98 | 0.928 | 0.941 | 6 |
| Hybrid dense=0.9 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=0.9 | detail | 0.90 | 0.98 | 0.98 | 0.932 | 0.945 |  |
| Hybrid dense=0.9 | mixed | 0.92 | 1.00 | 1.00 | 0.933 | 0.949 |  |
| Hybrid dense=0.9 | vague | 0.80 | 0.95 | 0.95 | 0.875 | 0.895 |  |
| Hybrid dense=1.0 | all | 0.86 | 0.96 | 0.98 | 0.907 | 0.925 | 5 |
| Hybrid dense=1.0 | confusable | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid dense=1.0 | detail | 0.87 | 0.97 | 0.98 | 0.909 | 0.927 |  |
| Hybrid dense=1.0 | mixed | 0.83 | 0.92 | 1.00 | 0.883 | 0.910 |  |
| Hybrid dense=1.0 | vague | 0.80 | 0.95 | 0.95 | 0.867 | 0.888 |  |

Cold network latency per query: embedding 381 ms (n=102), rerank of 50 passages 1690 ms (n=306).
The local ms/query column excludes network time (query embeddings and rerank results are cached).
