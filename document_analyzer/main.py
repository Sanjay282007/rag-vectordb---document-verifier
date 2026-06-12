import os
from dotenv import load_dotenv

load_dotenv()

def analyze_document(agreement_text: str, agreement_type: str):
    print(f"Analyzing {agreement_type} structure ready.")

if __name__ == "__main__":
    analyze_document("Party A agrees...", "Service Agreement")
