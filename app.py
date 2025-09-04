import streamlit as st
from editor import edit_pdf

st.set_page_config(page_title="AI PDF Editor", layout="wide")
st.title("🧠 Prompt-Based PDF Editor with AI")

uploaded_file = st.file_uploader("📄 Upload your PDF", type="pdf")

edit_type = st.selectbox("🎯 Select Action", ["Text Replacement", "Heading Alteration", "Text Highlighting"])
prompt = st.text_area("🧠 Enter Prompt")

if st.button("✨ Apply AI Edit") and uploaded_file and prompt:
    try:
        edited_bytes = edit_pdf(uploaded_file, prompt, action=edit_type)
        st.success("✅ PDF edited successfully!")
        st.download_button("📥 Download Edited PDF", data=edited_bytes, file_name="edited.pdf", mime="application/pdf")
    except Exception as e:
        st.error(f"❌ {type(e).__name__}: {e}")
