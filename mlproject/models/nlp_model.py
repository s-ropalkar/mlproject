# from transformers import pipeline
# from config.labels import PRIMARY_LABELS, ADVANCED_LABELS

# class GreenwashingClassifier:
#     def __init__(self):
#         """
#         Load Zero-Shot Classification Model
#         """
#         self.classifier = pipeline(
#             "zero-shot-classification",
#             model="facebook/bart-large-mnli"
#         )

#     def classify(self, text, use_advanced=False):
#         """
#         Classify text into sustainability intent categories
#         """
#         labels = ADVANCED_LABELS if use_advanced else PRIMARY_LABELS

#         result = self.classifier(text, labels)

#         return {
#             "label": result["labels"][0],
#             "confidence": float(result["scores"][0]),
#             "all_scores": dict(zip(result["labels"], result["scores"]))
#         }

#     def batch_classify(self, texts):
#         """
#         Classify multiple sentences (for scalability)
#         """
#         results = []

#         for text in texts:
#             res = self.classify(text)
#             results.append(res)

#         return results

from transformers import pipeline
from config.labels import PRIMARY_LABELS, ADVANCED_LABELS

class GreenwashingClassifier:
    def __init__(self):
        """
        Load Zero-Shot Classification Model
        """
        self.classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )

    def classify(self, text, use_advanced=True):
        """
        Classify text into sustainability intent categories
        """
        labels = ADVANCED_LABELS if use_advanced else PRIMARY_LABELS

        result = self.classifier(text, labels)

        return {
            "label": result["labels"][0],
            "confidence": float(result["scores"][0]),
            "all_scores": dict(zip(result["labels"], result["scores"]))
        }