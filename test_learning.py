# tests/test_learning.py
from app.learning import train_model, predict_fit

def test_learning_cycle():
    pairs = [
        ("Python FastAPI AWS", "Python intern LLM automation"),
        ("Excel bookkeeping cashier", "Python intern LLM automation"),
        ("NLP transformers docker", "Python intern LLM automation"),
        ("Customer support POS sales", "Python intern LLM automation"),
    ]
    labels = [1, 0, 1, 0]

    model = train_model(pairs, labels)

    p_good = predict_fit(model, "Python FastAPI", "Python intern LLM automation")
    p_bad = predict_fit(model, "Cashier POS", "Python intern LLM automation")

    assert 0 <= p_good <= 1
    assert 0 <= p_bad <= 1
    assert p_good > p_bad