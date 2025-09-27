# src/test_query.py
import requests

url = "http://127.0.0.1:8000/query"

question = input("Enter your question: ")
pdfs = ["pdfs/Data Analysis.pdf"]  # Update folder path

payload = {"question": question, "pdfs": pdfs}

try:
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        result = response.json()
        print("\n--- ANSWER ---")
        print(result.get("answer", "No answer returned"))
        print("\n--- SOURCES ---")
        for src in result.get("sources", []):
            print(f"ID: {src.get('id')}, Source: {src.get('source')}, Score: {src.get('score')}")
    else:
        print(f"Request failed with status code {response.status_code}")
except Exception as e:
    print("Error:", e)
