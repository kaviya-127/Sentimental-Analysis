# sentiment_analysis.py

from textblob import TextBlob

def analyze_sentiment(text):
    # Create a TextBlob object
    blob = TextBlob(text)
    
    # Get the sentiment polarity and subjectivity
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    
    # Determine sentiment based on polarity
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    
    return sentiment, polarity, subjectivity

def main():
    print("Sentiment Analysis Tool")
    text = input("Enter the text for sentiment analysis: ")
    
    sentiment, polarity, subjectivity = analyze_sentiment(text)
    
    print(f"\nSentiment: {sentiment}")
    print(f"Polarity: {polarity}")
    print(f"Subjectivity: {subjectivity}")

if __name__ == "__main__":
    main()
