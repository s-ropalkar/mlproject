"""Green Truth Auditor - Main testing and integration module"""

from utils.text_processing import clean_text
from utils.buzzword import detect_buzzwords
from utils.scraper import extract_text_from_url
from utils.certification import check_certification


def run_audit(input_text_or_url: str, brand: str = None) -> None:
    """
    Run Green Truth Auditor analysis on input text or URL.
    
    Logic Flow:
    1. Check if input is URL (starts with "http")
       - If yes: scrape content from URL
       - If no: treat as direct text
    2. Clean the text
    3. Detect buzzwords
    4. Check brand certification (if brand provided)
    5. Print results
    
    Args:
        input_text_or_url: Either plain text or URL starting with http
        brand: Optional brand name to check certification
    """
    print("\n" + "="*60)
    print("🌱 GREEN TRUTH AUDITOR - Analysis Report")
    print("="*60)
    
    # Step 1: Get text content
    if not input_text_or_url:
        print("❌ Error: Empty input provided")
        return
    
    # Check if input is a URL
    if input_text_or_url.startswith(("http://", "https://")):
        print("\n📍 Mode: URL Scraping")
        text_content = extract_text_from_url(input_text_or_url)
        if text_content is None:
            print("\n❌ Failed to retrieve content from URL")
            return
    else:
        print("\n📍 Mode: Direct Text Analysis")
        text_content = input_text_or_url
    
    # Step 2: Clean text
    print("\n🧹 Cleaning text...")
    cleaned_text = clean_text(text_content)
    
    if not cleaned_text:
        print("❌ Error: Text is empty after cleaning")
        return
    
    print(f"✓ Text cleaned successfully")
    
    # Step 3: Detect buzzwords
    print("\n🔎 Detecting buzzwords...")
    buzzwords = detect_buzzwords(cleaned_text)
    
    # Step 4: Check certification (if brand provided)
    print("\n📋 Checking certification...")
    if brand:
        certification = check_certification(brand)
    else:
        certification = None
    
    # Step 5: Print formatted results
    print("\n" + "-"*60)
    print("📊 AUDIT RESULTS")
    print("-"*60)
    
    # Cleaned Text
    print(f"\n✓ Cleaned Text:")
    print(f"  {cleaned_text[:150]}..." if len(cleaned_text) > 150 else f"  {cleaned_text}")
    
    # Buzzwords Found
    print(f"\n✓ Buzzwords Found: {len(buzzwords)}")
    if buzzwords:
        for bw in buzzwords:
            print(f"  → {bw}")
    else:
        print("  → None detected")
    
    # Certification Status
    if brand:
        print(f"\n✓ Certification Status for '{brand}':")
        if certification and certification != "Unknown":
            print(f"  ✅ {certification}")
        else:
            print(f"  ❓ {certification}")
    
    print("\n" + "="*60)
    print("Analysis Complete!")
    print("="*60 + "\n")


if __name__ == "__main__":
    # Example usage
    
    # Test 1: Direct text analysis
    test_text = "This eco-friendly and sustainable product is made from natural, organic materials that are environmentally safe!"
    run_audit(test_text, brand="EcoProducts")
    
    # Test 2: You can use URL like this:
    # run_audit("https://example.com", brand="SomeBrand")
    
    print("\n✅ All tests completed!")