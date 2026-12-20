# Retrieval baseline — POUR-for-Branding-Systems-and-CX

Source pin: `baa27a706145e443eb10b43c280fc587724f08c4`. 6 selected sources, 44 chunks in 1 compressed JSONL shard(s); 0 soft-target oversize chunks retained intact, 1 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five chunk-hit floor: 22/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 78.6% | 78.6% | 78.6% | 0.661 | 57.1% |
| fielded_lexical | 82.1% | 82.1% | 82.1% | 0.746 | 64.3% |
| lexical_fusion | 82.1% | 82.1% | 82.1% | 0.705 | 64.3% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 62.5% | 56.2% | 50.0% | 0.653 | 25.0% |
| fielded_lexical | 75.0% | 56.2% | 37.5% | 0.650 | 25.0% |
| lexical_fusion | 75.0% | 62.5% | 50.0% | 0.650 | 25.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

Observed floors are regression diagnostics, not targets or release criteria. The public challenge set is small. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, actual abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.

Environment: Python 3.12 and PyYAML 6.0.3. Existing repository tests run independently; only synthetic fixtures and local preview/export checks, no real publication.
