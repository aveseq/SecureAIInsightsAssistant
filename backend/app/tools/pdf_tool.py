import os
from pypdf import PdfReader

PDF_FOLDER = "pdfs"

documents = []

# Load all PDFs once
for file in os.listdir(PDF_FOLDER):

    if file.endswith(".pdf"):

        path = os.path.join(PDF_FOLDER, file)

        reader = PdfReader(path)

        text = ""

        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

        documents.append({
            "file": file,
            "content": text
        })

def search_pdf(query):

    results = []

    query_words = query.lower().split()

    for doc in documents:

        score = 0

        content = doc["content"].lower()

        for word in query_words:

            if word in content:
                score += 1

        if score > 0:

            results.append({
                "file": doc["file"],
                "content": doc["content"][:1500],
                "score": score
            })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:3]