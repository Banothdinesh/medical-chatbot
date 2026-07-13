from pathlib import Path
from pypdf import PdfReader, PdfWriter
from docling.document_converter import DocumentConverter
import json

# Data directory (sibling of this package)
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

PDF_PATH = DATA_DIR / "data (1).pdf"
CHUNK_SIZE = 5

converter = DocumentConverter()
reader = PdfReader(PDF_PATH)
total_pages = len(reader.pages)

# Stores all chunk conversion results
results = []

# Stores merged outputs
all_markdown = []
all_json = []

for start_page in range(0, total_pages, CHUNK_SIZE):
    end_page = min(start_page + CHUNK_SIZE, total_pages)

    # Create temporary PDF containing only the current chunk
    writer = PdfWriter()
    for page_num in range(start_page, end_page):
        writer.add_page(reader.pages[page_num])

    temp_pdf = Path(f"chunk_{start_page + 1}_{end_page}.pdf")

    with open(temp_pdf, "wb") as f:
        writer.write(f)

    print(f"Processing pages {start_page + 1}-{end_page}")

    # Convert chunk with Docling
    chunk_result = converter.convert(str(temp_pdf))

    # Store chunk result object
    results.append(chunk_result)

    # Collect outputs
    all_markdown.append(chunk_result.document.export_to_markdown())
    all_json.append(chunk_result.document.export_to_dict())

    # Delete temporary chunk file
    temp_pdf.unlink()

# Merge all markdown into a single document
final_markdown = "\n\n".join(all_markdown)

# Merge all JSON outputs
final_json = {
    "total_pages": total_pages,
    "chunk_size": CHUNK_SIZE,
    "chunks": all_json
}

# Save merged outputs
with open(DATA_DIR / "combined_output.md", "w", encoding="utf-8") as f:
    f.write(final_markdown)

with open(DATA_DIR / "combined_output.json", "w", encoding="utf-8") as f:
    json.dump(final_json, f, ensure_ascii=False, indent=2)

print(f"Completed processing {total_pages} pages in {len(results)} chunks.")

# Access merged results
print(final_markdown[:1000])  # Preview first 1000 chars
# print(final_json)           # Full JSON output