import requests
import os
import json
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def create_embedding(text_list):
    # https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"]
    return embedding


jsons = os.listdir("jsons")  # List all the jsons
my_dicts = []
chunk_id = 0

for json_file in jsons:
    with open(f"jsons/{json_file}", encoding="utf-8") as f:
        content = json.load(f)   # <-- content is LIST

    print(f"Creating Embeddings for {json_file}")

    # 🔧 CHANGE 1: content instead of content["chunks"]
    embeddings = create_embedding([c["text"] for c in content])

    # 🔧 CHANGE 2: iterate directly on content
    for i, chunk in enumerate(content):
        chunk["chunk_id"] = chunk_id
        chunk["embedding"] = embeddings[i]
        chunk_id += 1
        my_dicts.append(chunk)
df = pd.DataFrame.from_records(my_dicts)

joblib.dump(df, 'embeddings.joblib')
