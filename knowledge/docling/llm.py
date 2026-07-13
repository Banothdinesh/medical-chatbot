import os
import requests
import lancedb
from pathlib import Path

from sentence_transformers import SentenceTransformer

# Load embedding model
embed_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

# Connect LanceDB using a path relative to this file so the app works
# when run from the project root or other working directories.
base_dir = Path(__file__).resolve().parent
db_path = base_dir / "datadb" / "lancedb"

try:
    db = lancedb.connect(str(db_path))
    # try to open the expected table name
    try:
        table = db.open_table("docling")
    except Exception:
        table = None
except Exception:
    db = None
    table = None


def retrieve(query, top_k=5):

    query_vec = embed_model.encode(
        query,
        normalize_embeddings=True
    ).tolist()

    # If the table is not available, return an empty DataFrame with expected columns
    if table is None:
        import pandas as pd

        return pd.DataFrame(columns=["text", "vector"])[:0]

    results = (
        table.search(
            query=query_vec,
            query_type="vector",
            vector_column_name="vector"
        )
        .limit(top_k)
        .to_pandas()
    )

    return results


def build_context(results):

    context = ""

    for _, row in results.iterrows():

        context += row["text"]
        context += "\n\n"

    return context


def ask_llm(question, context):

    prompt = f"""
Answer ONLY using the provided context.

If the answer is not present in the context,
say i can't answer that.

Context:
{context}

Question:
{question}

Answer:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]



