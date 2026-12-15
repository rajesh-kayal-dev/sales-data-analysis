from pypdf import PdfReader

# Load PDF
reader = PdfReader("documents/pdf/sample.pdf")

# Extract text from all pages
for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text()

    print(f"\n--- PAGE {page_number} ---")
    print(text)
