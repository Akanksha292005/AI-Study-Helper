import streamlit as st
from collections import Counter
import re

st.set_page_config(page_title="AI Study Helper", layout="centered")

st.title("📚 AI Study Helper")
st.write("Summarize your notes and extract important keywords instantly.")

text = st.text_area("✍ Paste your study notes:")

# ---------- SUMMARY ----------
def summarize(text):
    sentences = text.split(".")
    return ".".join(sentences[:3]) + "."

# ---------- KEYWORDS ----------
def extract_keywords(text):
    words = re.findall(r'\b\w+\b', text.lower())
    stopwords = {"the","is","and","in","to","of","a","for","on","it"}
    filtered = [w for w in words if w not in stopwords and len(w) > 3]
    freq = Counter(filtered)
    return [word for word, count in freq.most_common(5)]

# ---------- BUTTON ACTION ----------
if st.button("🚀 Analyze Notes"):
    if text.strip() == "":
        st.warning("Please enter some notes!")
    else:
        summary = summarize(text)
        keywords = extract_keywords(text)

        st.subheader("📌 Summary")
        st.write(summary)

        st.subheader("🔑 Important Keywords")
        st.write(", ".join(keywords))

st.caption("✨ Beginner AI Study Tool — Built with Python + Streamlit")
