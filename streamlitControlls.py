import streamlit as st 
import pandas as pd

st.title("Hello, Streamlite !")
st.write(":streamlit: This is your fist streamlit app")
st.text("Lets get started")

name = st.text_input("Enter your name")


st.header("This si a header")
st.subheader("this is a subheader")
st.markdown("**Bold**, *Italic* , 'code', [Link](https://stremlit.io)")
st.code("for i in range(5): print(i)", language="python")

st.text_input("What is your name")
st.text_area("write something..")
st.number_input("Pick a Number", min_value=0,max_value=100)
st.slider("choose a range",0,100)
st.selectbox("Select a fruit",["Apple","Banana","Mango"])
st.multiselect("choode toppings",["cheese","tomato","olives"])
st.radio("pick one",["option A","option B "])
st.checkbox("I agree to the terms")

option = st.radio("Coose view", ["show chart","show Table"])
if option == "show chart":
    st.write("chart would apper here")
else:
    st.write("Table Would appear here")
    
with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password",type="password")
    submitted = st.form_submit_button("Login")
    
    if submitted:
        st.success(f"Welcome,{username}!")