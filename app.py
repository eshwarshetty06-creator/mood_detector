import streamlit as st
import cv2
from deepface import DeepFace

# ---- PAGE CONFIG ----
st.set_page_config(page_title="Mood Detection App 😊", page_icon="🙂", layout="centered")

# ---- LIGHT CLEAN CSS ----
st.markdown("""
    <style>
    body {
        background: linear-gradient(to bottom right, #f8f9fa, #e3f2fd);
        font-family: 'Poppins', sans-serif;
        color: #222;
    }

    [data-testid="stAppViewContainer"] {
        background: linear-gradient(to bottom right, #f8f9fa, #e3f2fd);
    }

    .title {
        text-align: center;
        font-size: 2.2rem;
        font-weight: 600;
        color: #1a237e;
        margin-bottom: 0.5em;
    }

    .subtitle {
        text-align: center;
        font-size: 1.1rem;
        color: #444;
        margin-bottom: 1.5em;
    }

    .mood-card {
        background: white;
        border-radius: 15px;
        padding: 1em;
        text-align: center;
        color: #333;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        width: 100%;
    }

    .mood-emoji {
        font-size: 2.5rem;
        margin-bottom: 0.5em;
    }

    .mood-text {
        font-size: 1.1rem;
        font-weight: 500;
        color: #1a237e;
    }

    button[kind="primary"] {
        background-color: #1976d2 !important;
        color: white !important;
        border-radius: 8px !important;
        border: none !important;
    }
    </style>
""", unsafe_allow_html=True)

# ---- PAGE HEADER ----
st.markdown("<div class='title'>🙂 Mood Detection App</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Analyze your emotion instantly using your webcam</div>", unsafe_allow_html=True)

# ---- FUNCTION TO GET MOOD MESSAGE ----
def get_message(mood):
    mood = mood.lower()
    messages = {
        "happy": ("😄", "You look happy! Keep spreading positivity!"),
        "sad": ("😢", "Feeling low? Remember, better days are ahead."),
        "angry": ("😠", "Take a breath — calm minds solve more!"),
        "surprise": ("😲", "Surprised? Something new just happened!"),
        "fear": ("😨", "Don’t worry, you’re doing great."),
        "neutral": ("🙂", "Calm and focused — perfect state of mind."),
        "disgust": ("😒", "Something bothering you? Let it go!")
    }
    return messages.get(mood, ("🙂", "Stay positive and confident!"))

# ---- BUTTON ----
start_button = st.button("▶️ Start Mood Detection", use_container_width=True)

frame_placeholder = st.empty()
mood_placeholder = st.empty()

if start_button:
    cam = cv2.VideoCapture(0)
    st.info("Camera started. Press **Stop** to end detection.")
    stop_button = st.button("⏹ Stop Detection", use_container_width=True)

    while cam.isOpened() and not stop_button:
        ret, frame = cam.read()
        if not ret:
            st.warning("⚠️ Unable to access your camera.")
            break

        try:
            result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
            if isinstance(result, list):
                result = result[0]
            mood = result.get('dominant_emotion', 'neutral')
            emoji, msg = get_message(mood)

            # Add mood overlay to frame
            cv2.putText(frame, f"Mood: {mood.upper()}", (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 150, 255), 2)

            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame_placeholder.image(frame, channels="RGB", use_container_width=True)

            mood_placeholder.markdown(
                f"""
                <div class='mood-card'>
                    <div class='mood-emoji'>{emoji}</div>
                    <div class='mood-text'>{msg}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        except:
            mood_placeholder.markdown(
                "<div class='mood-card'>❌ No face detected</div>",
                unsafe_allow_html=True
            )

    cam.release()
    st.success("🛑 Mood detection stopped.")
