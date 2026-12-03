
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="My First App",
    page_icon="Stramlit",
    layout="centered"
)

# Custom blue styling
st.markdown("""
<style>
.stApp {
    background-color: #EAF4FF;
}

.main-title {
    color: #1565C0;
    text-align: center;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    color: #1976D2;
    text-align: center;
    font-size: 18px;
}

.stTextInput input {
    border: 2px solid #2196F3;
    border-radius: 10px;
}

.stButton button {
    background-color: #1976D2;
    color: white;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# App interface
st.markdown(
    '<p class="main-title">Hello, Streamlit!</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Welcome to your first Streamlit application</p>',
    unsafe_allow_html=True
)

st.divider()

st.write("### 🚀 Let's get started!")

name = st.text_input("Enter your name", placeholder="Your name here...")

if st.button("Submit"):
    if name:
        st.success(f"Welcome, {name}! 🎉")
    else:
        st.warning("Please enter your name.")

st.caption("Made with Python and Streamlit ")
