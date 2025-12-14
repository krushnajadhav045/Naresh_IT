import streamlit as st
import google.generativeai as genai
from PIL import Image

# Configure Gemini API
genai.configure(api_key="YOUR_API_KEY")  # Replace with your actual key

# Load the Gemini model
model = genai.GenerativeModel('gemini-2.5-flash')

# Page config
st.set_page_config(page_title="Image Analytics with Gemini", layout="centered")

# ---------- Inject Custom CSS ----------
custom_css = 
<style>
    body {
        background-color: #f9f9f9;
        font-family: 'Segoe UI', sans-serif;
    }
    .main {
        padding-top: 20px;
        padding-bottom: 20px;
        background-color: #ffffff;
        border-radius: 12px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        padding: 30px;
    }
    h1 {
        color: #4a90e2;
        text-align: center;
        font-size: 2.5em;
    }
    .stTextInput > div > div > input {
        border-radius: 8px;
        padding: 10px;
    }
    .stButton > button {
        background-color: #4a90e2;
        color: white;
        padding: 10px 20px;
        border-radius: 8px;
        border: none;
        font-weight: bold;
        margin-top: 10px;
    }
    .stButton > button:hover {
        background-color: #357ABD;
    }
    hr {
        border: 1px solid #ddd;
        margin-top: 30px;
        margin-bottom: 30px;
    }
</style>

st.markdown(custom_css, unsafe_allow_html=True)

# ---------- App Layout ----------
st.markdown('<div class="main">', unsafe_allow_html=True)

st.title("🖼️ Image Analytics using Gemini AI")

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="📷 Uploaded Image", use_column_width=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    prompt = st.text_input("💬 Enter your prompt (e.g., 'Describe this image')")

    if st.button("Get AI Response"):
        with st.spinner("🔍 Analyzing image with Gemini..."):
            response = model.generate_content([prompt, image])
            st.markdown("<hr>", unsafe_allow_html=True)
            st.subheader("🤖 Gemini AI Response:")
            st.markdown(response.text)

st.markdown('</div>', unsafe_allow_html=True)
