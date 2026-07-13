import os
import requests
import openai
import lancedb
from dotenv import load_dotenv
from pathlib import Path

from sentence_transformers import SentenceTransformer

# Load environment variables from local .env if present
base_dir = Path(__file__).resolve().parent
load_dotenv(base_dir / ".env")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LOCAL_LLM_URL = os.getenv("LOCAL_LLM_URL", "http://localhost:11434")
USE_LOCAL_LLM = os.getenv("USE_LOCAL_LLM", "false").lower() in ("1", "true", "yes")

# Load embedding model
embed_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

# Connect LanceDB using a path relative to this file so the app works
# when run from the project root or other working directories.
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

    if USE_LOCAL_LLM:
        try:
            response = requests.post(
                f"{LOCAL_LLM_URL}/api/generate",
                json={
                    "model": "phi3:mini",
                    "prompt": prompt,
                    "stream": False
                },
                timeout=10,
            )
            response.raise_for_status()
            return response.json().get("response", "I couldn't get a response from the local model.")
        except Exception:
            pass

    if OPENAI_API_KEY:
        openai.api_key = OPENAI_API_KEY
        completion = openai.Completion.create(
            model="text-davinci-003",
            prompt=prompt,
            max_tokens=300,
            temperature=0.0,
        )
        return completion.choices[0].text.strip()

    return (
        "I cannot answer because no LLM is available. "
        "Set OPENAI_API_KEY in .env or start a local LLM server at localhost:11434."
    )



