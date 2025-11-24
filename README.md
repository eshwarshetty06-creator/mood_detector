Mood Detection App 🎭 (OpenCV + DeepFace + Streamlit)

This project detects a user’s mood in real-time using OpenCV, DeepFace, and Streamlit.
It captures video from the webcam, analyzes facial expressions, and displays the dominant emotion along with a message and emoji.

⭐ Features

Real-time emotion detection
Webcam integration
Clean UI using Streamlit
Emoji + motivational message based on detected mood
Works offline after model loads once

📂 Project Structure
├── app.py               # Streamlit Web App
├── mood_detector.py     # Simple OpenCV-based script
├── requirements.txt     # Required dependencies

🚀 How to Run
1. Install dependencies
pip install -r requirements.txt
2. Run the Streamlit app
streamlit run app.py
3. Or run the OpenCV script
python mood_detector.py

📦 Requirements

Main libraries used:
Streamlit
OpenCV
DeepFace
TensorFlow CPU

🎥 Demo

Starts webcam
Detects mood using DeepFace
Displays mood, emoji, and a helpful message

🧠 Supported Emotions

Happy
Sad
Angry
Surprise
Fear
Neutral
Disgust