import streamlit as st
import matplotlib.pyplot as plt
from backend import read_book, read_chapters, analyze_chapters

st.title("Book Sentiment Analyzer")
st.write("Upload a book to analyze chapter moods (positive and negative).")

# File uploader
uploaded_file = st.file_uploader("Upload a .txt book file", type=["txt"])
if uploaded_file is not None:
    book_text = uploaded_file.read().decode("utf-8")
    chapters = read_chapters(book_text)
    st.write(f"Total chapters found: {len(chapters)}")

    # Analyze sentiment
    sentiment_data = analyze_chapters(chapters)

    # Display table
    st.subheader("Chapter Sentiment Scores")
    st.table(sentiment_data)

    # Plot positive and negative scores
    chapter_numbers = [d["chapter"] for d in sentiment_data]
    positive = [d["pos"] for d in sentiment_data]
    negative = [d["neg"] for d in sentiment_data]

    plt.figure(figsize=(10,5))
    plt.plot(chapter_numbers, positive, marker='o', label="Positive")
    plt.plot(chapter_numbers, negative, marker='o', label="Negative")
    plt.xlabel("Chapter")
    plt.ylabel("Sentiment Score")
    plt.title("Chapter Mood Analysis")
    plt.legend()
    plt.grid(True)

    st.pyplot(plt)