"""Certification-related utilities for Green Truth Auditor"""

import os
from typing import Optional

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False


def is_valid_cert(cert_name: str) -> bool:
    """Original placeholder function for valid certs"""
    valid_certs = {"AWS Certified Solutions Architect", "Azure Fundamentals", "Google Cloud Associate"}
    return cert_name in valid_certs


def check_certification(brand: str, csv_path: str = "data/certifications.csv") -> str:
    """
    Check if a brand has valid sustainability certification.
    
    Process:
    1. Load CSV file with pandas
    2. Search for brand in certifications database
    3. Handle missing values and errors
    4. Return certification status
    
    Args:
        brand: Brand name to check
        csv_path: Path to certifications CSV file
        
    Returns:
        Certification name if found, "Unknown" if not found
    """
    try:
        # Check if pandas is available
        if not PANDAS_AVAILABLE:
            print("⚠️  Warning: pandas not installed - using fallback")
            return is_valid_cert(brand)
        
        # Handle None or empty brand
        if not brand or not isinstance(brand, str):
            return "Unknown"
        
        # Check if CSV file exists
        if not os.path.exists(csv_path):
            print(f"⚠️  Warning: CSV file not found at {csv_path}")
            print("   Certifications will be marked as Unknown")
            return "Unknown"
        
        # Load CSV file
        try:
            df = pd.read_csv(csv_path)
        except Exception as e:
            print(f"❌ Error reading CSV: {str(e)}")
            return "Unknown"
        
        # Check if required columns exist
        if 'brand' not in df.columns:
            print("❌ Error: 'brand' column not found in CSV")
            return "Unknown"
        
        # Search for brand (case-insensitive)
        # Handle NaN/missing values in the dataframe
        df['brand'] = df['brand'].fillna('')  # Replace NaN with empty string
        brand_lower = brand.lower().strip()
        
        # Find matching brand
        matches = df[df['brand'].str.lower().str.strip() == brand_lower]
        
        if not matches.empty:
            # Get certification from first match
            cert = matches.iloc[0].get('certification', 'Unknown')
            # Handle NaN certification values
            if pd.isna(cert):
                return "Unknown"
            return str(cert).strip()
        
        return "Unknown"
        
    except Exception as e:
        print(f"❌ Error checking certification: {str(e)}")
        return "Unknown"
