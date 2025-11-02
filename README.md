# Kid-Safe Mood Detector

A simple web app built with Streamlit and TextBlob that detects the mood of a short sentence and returns a kid-friendly emoji (😀 😐 😞) with a one-line explanation. Suitable for students aged 12–16.

## What the Project Does and How Kids Learn from It
This app introduces basic text classification (sentiment analysis) in a fun, interactive way. Kids learn how computers can "understand" emotions in text using simple rules, fostering curiosity about AI without overwhelming complexity. It teaches programming basics (Python, libraries), problem-solving, and digital safety (filtering inappropriate content).

## Setup and Run Instructions
1. Install Python 3.9+.
2. Clone this repo: `git clone https://github.com/yourusername/kid-mood-detector.git`
3. Install dependencies: `pip install -r requirements.txt`
4. Run the app: `streamlit run app.py`
5. Open the local URL in your browser.

## How You'd Teach It in 60 Minutes
See the attached `lesson_plan.pdf` for a detailed 60-minute lesson plan.

## Known Limitations
- Uses basic sentiment rules; may misclassify nuanced or sarcastic text.
- Bad word list is small and English-only; not exhaustive.
- No advanced AI; relies on TextBlob's lightweight analysis.
- Teacher Mode diagram is text-based for simplicity.