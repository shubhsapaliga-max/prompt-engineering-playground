import streamlit as st
from utils import generate_response

st.title("Prompt Engineering Playground")

prompt=st.text_area("Enter your prompt")

tem1=st.slider("Temperature 1",0.0,1.5,0.3)
tem2=st.slider("Temperature 2",0.0,1.5,0.9)

if st.button("Compare Responses"): 

    response1=generate_response(prompt,tem1)
    response2=generate_response(prompt,tem2)

    col1,col2=st.columns(2)

    with col1:
        st.subheader(f"Temp {tem1}")
        st.write(response1)

    with col2: 
        st.subheader(f"Temp {tem2}")
        st.write(response2)