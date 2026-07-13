import requests
import lancedb

from sentence_transformers import SentenceTransformer

# Load embedding model
embed_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

# Connect LanceDB
db = lancedb.connect("datadb/lancedb")
table = db.open_table("docling")


def retrieve(query, top_k=5):

    query_vec = embed_model.encode(
        query,
        normalize_embeddings=True
    ).tolist()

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



