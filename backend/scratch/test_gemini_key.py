import os
import sys
from google import genai

def test_key(api_key, label):
    print(f"Testing {label}: {api_key[:10]}...")
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.list()
        print(f"Success: {label} is valid.")
    except Exception as e:
        print(f"Error: {label} failed. {str(e)}")

# Test both
test_key("AIzaSyDlBiQ7flkOoDy54ngBi7I_FyDYbNLooeE", "Original Key")
test_key("AIzaSyDEtDygD8Qh6T66uBZoPjgZx9UKMOgHe9Q", "Root Env Key")
