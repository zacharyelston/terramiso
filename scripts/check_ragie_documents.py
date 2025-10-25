#!/usr/bin/env python3
"""
Check Ragie documents using the official API endpoint
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RAGIE_API_KEY")
BASE_URL = "https://api.ragie.ai"

def list_documents_official():
    """Try the official /documents endpoint"""
    try:
        response = requests.get(
            f"{BASE_URL}/documents",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            timeout=30
        )
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def list_documents_with_partition():
    """Try with partition parameter"""
    try:
        response = requests.get(
            f"{BASE_URL}/documents",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            params={"partition": "answera"},
            timeout=30
        )
        
        print(f"\nWith partition filter:")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    print("Checking Ragie documents API...")
    print("\n1. Official /documents endpoint:")
    result1 = list_documents_official()
    
    print("\n2. With partition filter:")
    result2 = list_documents_with_partition()
