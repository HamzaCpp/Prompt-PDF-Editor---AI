# editor.py

import fitz  # PyMuPDF
import os
import uuid
from utils import humanize_text

def edit_pdf(uploaded_file, prompt, action="Text Replacement"):
    # Load PDF from uploaded file stream
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")

    for page in doc:
        matches = page.search_for(prompt)
        if not matches:
            continue

        for rect in matches:
            # Erase original text
            page.draw_rect(rect, color=(1, 1, 1), fill=(1, 1, 1))

            # Humanize using Gemini
            new_text = humanize_text(prompt)

            # Write humanized text in same position
            page.insert_text(rect.tl, new_text, fontsize=12, color=(0, 0, 0))

    # 🔥 Create truly temporary path with UUID, and close file properly before deleting
    temp_filename = f"edited_{uuid.uuid4().hex}.pdf"
    temp_path = os.path.join("temp_files", temp_filename)
    os.makedirs("temp_files", exist_ok=True)

    doc.save(temp_path)
    doc.close()

    # Read the file as bytes
    with open(temp_path, "rb") as f:
        edited_pdf_bytes = f.read()

    # Try deleting after reading
    try:
        os.remove(temp_path)
    except Exception as e:
        print(f"⚠️ Could not delete temp file: {e}")

    return edited_pdf_bytes
