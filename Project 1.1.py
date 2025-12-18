import streamlit as st
from fer import FER
import numpy as np
from PIL import Image

EMOTION_ADVICE = {
    "happy": "You appear happy. Maintain this positive momentum and share positivity.",
    "sad": "You appear sad. Consider rest, reflection, or talking to someone you trust.",
    "angry": "You appear angry. Slow breathing or a short break may help.",
    "fear": "You appear fearful. Grounding techniques can reduce anxiety.",
    "surprise": "You appear surprised. Pause briefly before responding.",
    "disgust": "You appear uncomfortable. Identifying the cause may help.",
    "neutral": "You appear emotionally neutral. This is a good state for focus."
}

st.set_page_config(page_title="Emotion Recognition", layout="centered")
st.title("Facial Emotion Recognition System")
st.write("Upload a face image or capture one using your camera.")

option = st.radio("Select input method:", ("Upload Image", "Use Camera"))

image = None

if option == "Upload Image":
    uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")

elif option == "Use Camera":
    camera_image = st.camera_input("Capture image")
    if camera_image:
        image = Image.open(camera_image).convert("RGB")

if image:
    st.image(image, caption="Input Image", use_container_width=True)

    with st.spinner("Analyzing emotion..."):
        # Convert image to RGB float32 [0,1] array
        img_array = np.array(image).astype(np.float32) / 255.0

        detector = FER(mtcnn=True)

        try:
            results = detector.detect_emotions(img_array)

            if not results:
                st.warning("No face detected. Please try a clearer image.")
            else:
                emotions = results[0]["emotions"]
                dominant_emotion = max(emotions, key=emotions.get)

                st.subheader("Result")
                st.write(f"**Detected Emotion:** {dominant_emotion.capitalize()}")
                st.write(f"**Recommendation:** {EMOTION_ADVICE[dominant_emotion]}")
        except Exception as e:
            st.error(f"Error during emotion detection: {str(e)}")
