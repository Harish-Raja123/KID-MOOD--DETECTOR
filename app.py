import streamlit as st
from textblob import TextBlob

# Predefined list of bad words to filter (simple, kid-safe list; expand if needed)
BAD_WORDS = [
    "damn", "hell", "shit", "fuck", "ass", "bitch", "bastard", "crap", "piss", "dick", "pussy", "cock", "tits", "boobs", "idiot", "stupid", "hate", "kill", "die"
]

def is_inappropriate(text):
    """Check if text contains bad words."""
    words = text.lower().split()
    return any(word in BAD_WORDS for word in words)

def detect_mood(text):
    """Detect mood using TextBlob sentiment."""
    if not text.strip():
        return "😐", "Please enter a sentence!"
    
    if is_inappropriate(text):
        return "😐", "Please keep it appropriate!"
    
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    if polarity > 0.1:
        return "😀", "Sounds happy!"
    elif polarity < -0.1:
        return "😞", "Sounds sad."
    else:
        return "😐", "Sounds neutral."

# Streamlit App
st.title("Kid-Safe Mood Detector")
st.write("Enter a short sentence, and I'll tell you its mood with an emoji!")

# Input
user_input = st.text_input("Your sentence:", placeholder="e.g., I love coding!")

# Output
if user_input:
    emoji, explanation = detect_mood(user_input)
    st.write(f"**Mood:** {emoji} {explanation}")

# Teacher Mode Toggle
if st.checkbox("Teacher Mode (Show How It Works)"):
    st.write("### How the App Works:")
    st.code("""
    Input Sentence
         |
         v
    Check for Bad Words (Filter)
         |
         v
    TextBlob Sentiment Analysis
         |
         +--> Polarity > 0.1: Happy 😀
         |
         +--> Polarity < -0.1: Sad 😞
         |
         +--> Else: Neutral 😐
    """)
    st.write("This is a simple rule-based system using TextBlob to analyze feelings in text!")
