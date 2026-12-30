# Sentri: AI Customer Review Analysis

Sentri turns customer reviews into sentiment statistics, positive and negative summaries, and question answering with review citations.

## Features

- **Sentiment classification:** positive or negative, using a fine-tuned RoBERTa model
- **Summaries:** separate positive and negative points, each citing review IDs
- **Q&A:** semantic search finds relevant reviews, then an LLM answers from them
- **Safeguards:** redacts email addresses and phone-like numbers, and instructs the LLM to ignore commands inside reviews

## Tech stack

Python, PyTorch, Hugging Face, scikit-learn, Sentence Transformers, LangChain, Groq (`openai/gpt-oss-120b`)

## Data

The raw data had 153,293 reviews. After removing neutral rows, 99,280 balanced reviews remained.

| Split | Reviews |
|---|---|
| Train | 71,946 |
| Validation | 12,559 |
| Test | 14,775 |

## Results

### Sentiment models (1,002 unseen reviews, 3 sources)

| Model | Macro F1 | Airline tweets | Long movie reviews | Rotten Tomatoes |
|---|---|---|---|---|
| **RoBERTa** | **87.6%** | 96.1% | 80.1% | 86.4% |
| TF-IDF + Logistic Regression | 83.9% | 90.7% | 88.3% | 72.8% |
| BiLSTM | 77.9% | 89.8% | 72.2% | 71.7% |

### Retrieval (synthetic test: 25 queries, 50 reviews)

| Recall@10 | MRR | Precision@5 |
|---|---|---|
| 94.7% | 0.933 | 0.352 |

Most queries have only two relevant reviews, which limits Precision@5.

### LLM evaluation (100 cases: 81 Q&A, 19 summaries)

| Metric | Q&A | Summaries |
|---|---|---|
| Faithfulness (out of 5) | 4.99 | 5.00 |
| Correctness (out of 5) | 4.93 | 5.00 |
| Completeness (out of 5) | 4.91 | 4.95 |
| No overgeneralising (out of 5) | 4.84 | 4.26 |
| Citation precision | 100% | 100% |
| Citation recall | 99% | 100% |

Scores out of 5 were judged by an LLM. This evaluation was run before semantic retrieval was added.

## Usage

```bash
# Try the summary and Q&A functions on sample reviews
python -m Backend.model.LLM

# Run the LLM evaluation
python eval/evaluate_llm.py

# Run the retrieval evaluation
python add_airline_cases.py
python evaluate_retriver.py
```

## Limitations

- Long movie reviews are RoBERTa's weakest source.
- Summaries use only the first 30 reviews, and each review is cut to 500 characters.
- The retrieval and LLM tests use small, clean datasets.
