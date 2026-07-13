import json
from pathlib import Path

from docling.chunking import HybridChunker
from docling_core.types.doc import DoclingDocument
from transformers import AutoTokenizer

# Data directory (sibling of this package)
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Load extraction output
with open(
    DATA_DIR / "combined_output.json",
    "r",
    encoding="utf-8"
) as f:
    extraction_data = json.load(f)

# HF tokenizer
tokenizer = AutoTokenizer.from_pretrained(
    "sentence-transformers/all-MiniLM-L6-v2"
)

chunker = HybridChunker(
    tokenizer=tokenizer,
    max_tokens=512,
    merge_peers=True,
)

all_chunks = []

# Rebuild Docling documents from JSON
for doc_dict in extraction_data["chunks"]:

    doc = DoclingDocument.model_validate(doc_dict)

    chunks = list(
        chunker.chunk(dl_doc=doc)
    )

    all_chunks.extend(chunks)

print("Total chunks:", len(all_chunks))

# Save chunk data for embeddings
chunk_data = []

for chunk in all_chunks:

    chunk_data.append({
        "text": chunk.text,
        "headings": chunk.meta.headings,
        "filename": (
            chunk.meta.origin.filename
            if chunk.meta.origin
            else None
        )
    })

with open(
    DATA_DIR / "chunks.json",
    "w",
    encoding="utf-8"
) as f:
    json.dump(
        chunk_data,
        f,
        ensure_ascii=False,
        indent=2
    )
