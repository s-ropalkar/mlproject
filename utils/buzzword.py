"""Buzzword detection utilities for Green Truth Auditor"""

# Eco-related buzzwords commonly used in greenwashing
BUZZWORDS = [
    "eco-friendly",
    "green",
    "natural",
    "sustainable",
    "organic",
    "environmentally safe"
]


def detect_buzzwords(text: str) -> list:
    """
    Detect buzzwords in text with case-insensitive matching.
    
    Features:
    - Case-insensitive search
    - Removes duplicate matches
    - Returns empty list if no buzzwords found
    - Safe handling of None/empty input
    
    Args:
        text: Text to search for buzzwords
        
    Returns:
        List of detected buzzwords (no duplicates)
    """
    # Handle None or empty input
    if not text or not isinstance(text, str):
        return []
    
    # Convert text to lowercase for case-insensitive matching
    text_lower = text.lower()
    
    # Find all buzzwords present in text (avoiding duplicates)
    found = []
    seen = set()  # Track already-found buzzwords
    
    for buzzword in BUZZWORDS:
        # Check if buzzword exists in text and hasn't been added yet
        if buzzword.lower() in text_lower and buzzword not in seen:
            found.append(buzzword)
            seen.add(buzzword)
    
    return found
