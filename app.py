# import streamlit as st

# st.title("TextClean Pro")

# text = st.text_area("Enter Text")

# uploaded_file = st.file_uploader("Upload TXT File")


# if uploaded_file:
#     text = uploaded_file.read().decode()

# if st.button("Analyze"):
#     st.write(text)


import streamlit as st

from cleaner.cleaning import clean_text
from cleaner.tokenizer import tokenize_text

from extractor.email import extract_emails
from extractor.phone import extract_phones
from extractor.url import extract_urls

from analyzer.stats import get_text_stats
from analyzer.frequency import word_frequency
from analyzer.language import detect_language
from analyzer.sentiment import analyze_sentiment

# from visualization.wordcloud_chart import generate_wordcloud

from utils.pdf_reader import read_pdf

st.set_page_config(page_title="TextClean Pro", layout="wide")

st.title("🧠 TextClean Pro")

st.subheader("NLP Document Analyzer")


uploaded_file = st.file_uploader("Upload TXT or PDF", type=["txt", "pdf"])

text = ""

if uploaded_file:
    if uploaded_file.name.endswith(".pdf"):
        text = read_pdf(uploaded_file)

    else:
        text = uploaded_file.read().decode()

else:
    text = st.text_area("Paste Text")


cleaned = clean_text(text)

tokens = tokenize_text(cleaned)

emails = extract_emails(text)

phones = extract_phones(text)

urls = extract_urls(text)

stats = get_text_stats(cleaned)

freq_df = word_frequency(tokens)

language = detect_language(text)

sentiment = analyze_sentiment(text)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Words", stats["Word Count"])

col2.metric("Characters", stats["Character Count"])

col3.metric("Vocabulary", stats["Vocabulary Size"])

col4.metric("Language", language)


col1, col2, col3, col4 = st.columns(4)

col1.metric("Words", stats["Word Count"])

col2.metric("Characters", stats["Character Count"])

col3.metric("Vocabulary", stats["Vocabulary Size"])

col4.metric("Language", language)

st.subheader("Cleaned Text")

st.write(cleaned)

st.subheader("Emails")

st.write(emails)

st.subheader("Phones")

st.write(phones)

st.subheader("URLs")

st.write(urls)


st.subheader("Emails")

st.write(emails)

st.subheader("Phones")

st.write(phones)

st.subheader("URLs")

st.write(urls)

st.subheader("Word Frequency")

st.dataframe(freq_df)

# st.subheader("Word Cloud")
# fig = generate_wordcloud(cleaned)

# if fig:
#     st.pyplot(fig)
# else:
#     st.warning("Not enough text to generate word cloud.")

csv = freq_df.to_csv(index=False)

st.download_button("Download CSV", csv, file_name="word_frequency.csv")
