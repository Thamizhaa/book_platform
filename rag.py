from sentence_transformers import SentenceTransformer
import chromadb

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Persistent ChromaDB client (NEW WAY)
client = chromadb.PersistentClient(path="chroma_db")

# Create or get collection
collection = client.get_or_create_collection(name="books")


def add_books_to_rag(books):
    global collection
    collection = client.get_or_create_collection(name="books")

    for book in books:
        embedding = model.encode(book.description).tolist()

        collection.add(
            ids=[str(book.id)],
            documents=[book.description],
            metadatas=[{
                "title": book.title,
                "author": book.author
            }],
            embeddings=[embedding]
        )


def query_rag(question):
    query_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2
    )

    documents = results.get("documents", [[]])[0]

    if not documents:
        return "No relevant information found."

    context = " ".join(documents)

    return f"Based on the books, here’s what I found:\n\n{context}"


def recommend_books(book_title):
    # Get all book documents
    all_docs = collection.get(include=["metadatas", "embeddings"])

    metadatas = all_docs["metadatas"]
    embeddings = all_docs["embeddings"]

    # Flatten metadata
    titles = [meta["title"] for meta in metadatas]

    book_title_lower = book_title.lower()

    # Find the matching book
    matched_index = None
    for i, title in enumerate(titles):
        if title.lower() == book_title_lower:
            matched_index = i
            break

    if matched_index is None:
        return "Book not found in database."

    # Get embedding of that book
    query_embedding = embeddings[matched_index]

    # Query collection for nearest neighbors
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2,
        include=["metadatas"]
    )

    recommended = results["metadatas"][0]

    # Exclude the queried book itself
    recommendations = [
        f"{b['title']} by {b['author']}" for b in recommended if b["title"].lower() != book_title_lower
    ]

    if not recommendations:
        return "No recommendations found."

    return "You might also like:\n" + "\n".join(recommendations)