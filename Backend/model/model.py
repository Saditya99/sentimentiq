from transformers import pipeline

load_dotenv()
MODEL_PATH = os.getenv("MODEL_PATH")

_model = None


def load_model():
    global _model
    if _model is None:
        _model = pipeline(
            "text-classification",
            model=Model_Path,
            tokenizer=Model_Path,
            local_files_only=True,
            truncation=True,
            max_length=512,
        )
    return _model


def predict_reviews(texts: list[str], classifier=None) -> list[dict]:
    model = classifier or load_model()
    results = model(texts, batch_size=32)
    return [
        {
            "text": text,
            "date": None,
            "label": res["label"].lower(),
            "confidence": float(res["score"]),
        }
        for text, res in zip(texts, results)
    ]