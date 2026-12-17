
import fitz

def extract_pdf(pdf_bytes, source_name):

    pages = []

    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    for page_number, page in enumerate(document):

        text = page.get_text("text").strip()

        if text:
            pages.append({
                "text": text,
                "page": page_number + 1,
                "source": source_name
            })

    document.close()

    return pages
