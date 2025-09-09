from nltk.sentiment import SentimentIntensityAnalyzer
import re

# Initialize sentiment analyzer
analyzer = SentimentIntensityAnalyzer()

def read_book(file_path):
    """Read the full book content"""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def read_chapters(book_text):
    """Split book into chapters"""
    pattern = re.compile(r"Chapter [0-9]+", re.IGNORECASE)
    chapters = re.split(pattern, book_text)
    return [ch.strip() for ch in chapters if ch.strip()]

def analyze_chapters(chapters):
    """Analyze sentiment per chapter"""
    results = []
    for nr, chapter in enumerate(chapters, start=1):
        scores = analyzer.polarity_scores(chapter)
        results.append({"chapter": nr, **scores})
    return results


if __name__=="__main__":
    print("")