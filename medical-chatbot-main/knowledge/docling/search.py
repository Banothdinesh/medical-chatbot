import lancedb
from sentence_transformers import SentenceTransformer

# --------------------------------------------------------------
# Connect to the database
# --------------------------------------------------------------

uri = "datadb/lancedb"
db = lancedb.connect(uri)


# --------------------------------------------------------------
# Load the table
# --------------------------------------------------------------

table = db.open_table("docling")


# --------------------------------------------------------------
# Search the table
# --------------------------------------------------------------

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

# Compute the query embedding locally and pass the vector to LanceDB
query_vec = model.encode("what's medication for snake bite?", normalize_embeddings=True).tolist()

result = table.search(
	query=query_vec,
	query_type="vector",
	vector_column_name="vector",
).limit(3)

df = result.to_pandas()
print(df)

result