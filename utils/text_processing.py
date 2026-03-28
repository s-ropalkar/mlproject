"""Text processing utilities for Green Truth Auditor"""

import re


def normalize_text(text: str) -> str:
    """Normalize whitespace and lowercase text."""
    return " ".join(text.strip().lower().split())


def clean_text(text: str) -> str:
    """
    Clean and normalize text for analysis.
    
    Steps:
    1. Handle None/empty input safely
    2. Convert to lowercase for consistency
    3. Remove extra whitespace
    4. Remove special characters (keep only alphanumeric, spaces, and hyphens)
    
    Args:
        text: Input text to clean
        
    Returns:
        Cleaned text string, or empty string if input is None/empty
    """
    # Handle None or empty input safely
    if not text or not isinstance(text, str):
        return ""
    
    # Step 1: Strip leading/trailing whitespace and convert to lowercase
    cleaned = text.strip().lower()
    
    # Step 2: Remove extra spaces (multiple spaces to single space)
    cleaned = " ".join(cleaned.split())
    
    # Step 3: Remove special characters except spaces and hyphens
    # Keep: letters, numbers, spaces, and hyphens for hyphenated words
    cleaned = re.sub(r'[^a-z0-9\s\-]', '', cleaned)
    
    # Step 4: Clean up any leftover extra spaces created by removal
    cleaned = " ".join(cleaned.split())
    
    return cleaned
