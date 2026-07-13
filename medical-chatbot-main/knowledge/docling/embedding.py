import json
from pathlib import Path

import lancedb
from sentence_transformers import SentenceTransformer

# Data directory (sibling of this package)
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# -------------------------------------
# Load chunks.json
# -------------------------------------

with open(
    DATA_DIR / "chunks.json",
    "r",
    encoding="utf-8",
) as f:
    chunks = json.load(f)

print("Loaded chunks:", len(chunks))

# -------------------------------------
# Load Local Embedding Model
# -------------------------------------

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

# -------------------------------------
# LanceDB
# -------------------------------------

db = lancedb.connect("datadb/lancedb")

# -------------------------------------
# Prepare rows with embeddings
# -------------------------------------

processed_chunks = []

for chunk in chunks:
    text = chunk["text"]

    embedding = model.encode(
        text,
        normalize_embeddings=True
    ).tolist()

    processed_chunks.append(
        {
            "text": text,
            "vector": embedding,
            "metadata": {
                "filename": chunk.get("filename"),
                "title": (
                    chunk["headings"][0]
                    if chunk.get("headings")
                    else None
                ),
            },
        }
    )

print("Prepared:", len(processed_chunks))

# -------------------------------------
# Create Table
# -------------------------------------

table = db.create_table(
    "docling",
    data=processed_chunks,
    mode="overwrite",
)

print("Rows stored:", table.count_rows())    