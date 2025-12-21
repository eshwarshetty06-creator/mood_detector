<div align="center">

  <h1>🎭 Real-Time Mood Detector</h1>
  
  <p>
    <b>An AI-powered application that reads your emotions instantly!</b>
  </p>

  <p>
    <a href="https://www.python.org/">
      <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
    </a>
    <a href="https://streamlit.io/">
      <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white" alt="Streamlit">
    </a>
    <a href="https://opencv.org/">
      <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV">
    </a>
    <a href="https://github.com/serengil/deepface">
      <img src="https://img.shields.io/badge/DeepFace-AI-orange?style=for-the-badge" alt="DeepFace">
    </a>
  </p>

  <br />

  <img src="Demo performed/Screenshot (4).png" alt="Mood Detector Demo" width="700" style="border-radius: 10px; box-shadow: 0px 4px 10px rgba(0,0,0,0.2);">

  <br />
  <br />

</div>

---

## 🌟 Overview

**Mood Detector** is a cutting-edge computer vision application that leverages deep learning to analyze human facial expressions in real-time. Built with **DeepFace** and **OpenCV**, and wrapped in a beautiful **Streamlit** interface, this app doesn't just tell you what you're feeling—it responds with personalized motivational messages and emojis to brighten your day! 

Whether you're happy, sad, or surprised, Mood Detector sees it all. 👁️✨

## 🚀 Key Features

*   **Real-Time Detection**: Instantly identifies 7 core emotions (Happy, Sad, Angry, Surprise, Fear, Neutral, Disgust) via webcam.
*   **Smart & Adaptive**: Uses the powerful **DeepFace** library for high-accuracy emotion analysis.
*   **Interactive UI**: A clean, modern interface powered by **Streamlit** with dynamic mood cards.
*   **Motivational Feedback**: Get a unique, uplifting message tailored to your current mood.
*   **Dual Modes**: Run it as a full-fledged Web App or a lightweight CLI/GUI script.
*   **Privacy First**: All processing happens locally on your machine. No images are sent to the cloud. 🔒

## 🛠️ Tech Stack

*   **Language**: Python 🐍
*   **Computer Vision**: OpenCV
*   **Deep Learning**: DeepFace (TensorFlow backend)
*   **Frontend**: Streamlit
*   **Environment management**: Pip

## 📂 Project Structure

```bash
Mood-Detector/
├── .git/
├── Demo performed/
│   ├── Screenshot (1).png
│   └── Screenshot (4).png
├── mood_env/                # Virtual Environment
├── app.py                   # 🎨 Main Streamlit Application
├── mood_detector.py         # 🖥️ Standalone OpenCV Script
├── requirements.txt         # 📦 Dependencies
└── README.md                # 📄 Project Documentation
```

## ⚡ Getting Started

Follow these steps to set up the project locally.

### Prerequisites

*   Python 3.8 or higher installed.
*   A webcam connected to your computer.

### Installation

1.  **Clone the Repository** (if using git)
    ```bash
    git clone https://github.com/yourusername/Mood-Detector.git
    cd Mood-Detector
    ```

2.  **Create a Virtual Environment** (Recommended)
    ```bash
    # Windows
    python -m venv mood_env
    .\mood_env\Scripts\activate

    # Mac/Linux
    python3 -m venv mood_env
    source mood_env/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

## 🎮 Usage

You can run the application in two ways:

### Option 1: The Modern Web App (Recommended)
Launch the Streamlit interface for the full experience.
```bash
streamlit run app.py
```
*   Click **▶️ Start Mood Detection** to begin.
*   Click **⏹ Stop Detection** to end the session.

### Option 2: The Lightweight Script
Run the raw OpenCV window version.
```bash
python mood_detector.py
```
*   Press **'q'** to quit the window.

## 📸 Demo

> *See the magic in action!*

| Happy 😄 | Surprise 😲 |
|:---:|:---:|
| *"You look happy! Keep spreading positivity!"* | *"Surprised? Something new just happened!"* |

*(The app detects your face and overlays the emotion + plays a relevant message card)*

## 🤝 Contributing

Contributions are welcome! If you have ideas for more emotions or better UI, feel free to fork the repo and submit a pull request.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<div align="center">
  <b>Made with ❤️ by Eshwar Shetty</b>
</div>