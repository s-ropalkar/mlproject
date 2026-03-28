from transformers import pipeline

classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

result = classifier(
    "This product is dangerous",
    ["safe", "unsafe", "neutral"]
)

print(result)