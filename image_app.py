import streamlit  as st
import google.generativeai as genai
from PIL import Image
genai.configure(api_key="AIzaSyANb9UwU3cI-cZkd9Iu9IFoskxgE0eDONA")
model=genai.GenerativeModel('gemini-2.5-flash')
st.header("Image Analytics")
uploaded_file=st.file_uploader("upload image",
                             type=["img","jpg","png"])
if uploaded_file is not None:
    st.image(Image.open(uploaded_file))
    prompt=st.text_input("Enter text")
    if st.button("GETBRASPONSE"):
        img=Image.open(uploaded_file)
        model=genai.GenerativeModel('gemini-2.5-flash')
        response=model.generate_content([prompt,img])
        st.markdown(response.text)

