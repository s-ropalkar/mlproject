# from services.auditor import SustainabilityAuditor
# import sys
# import os

# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# auditor = SustainabilityAuditor()

# test_cases = [
#     "This product is 100% eco-friendly and natural",
#     "Certified organic by USDA and uses 30% less water",
#     "Green and sustainable choice for your lifestyle",
#     "Approved by global environmental standards"
# ]

# for text in test_cases:
#     print("\nINPUT:", text)
    
#     result = auditor.audit(text)
    
#     print("OUTPUT:", result["final_category"])
#     print("LABEL:", result["predicted_label"])
#     print("CONFIDENCE:", result["confidence"])
# # // python -m tests.test_model
from services.auditor import SustainabilityAuditor

auditor = SustainabilityAuditor()

test_cases = [
    "This product is 100% eco-friendly and natural",
    "Certified organic by USDA and uses 30% less water",
    "Green and sustainable choice for your lifestyle",
    "Approved by global environmental standards"
]

for text in test_cases:
    print("\nINPUT:", text)

    result = auditor.audit(text)

    print("OUTPUT:", result["final_category"])
    print("LABEL:", result["predicted_label"])
    print("CONFIDENCE:", result["confidence"])
    print("BUZZWORDS:", result["buzzwords_detected"])
    print("EXPLANATION:", result["explanation"])