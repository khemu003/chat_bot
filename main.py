from dotenv import load_dotenv
load_dotenv()
import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel('gemini-1.5-flash')

def my_output(query):
    response = model.generate_content(query)
    return response.text

st.set_page_config(page_title="Chat Bot")
st.title("Chat Bot")
input = st.text_input('Input', key='input')
submit = st.button('submit')
st.write("Recommendation")

input1 = "what is python?"
submit1 = st.button(input1)
input2 = "what is Top 5 languages in programming?"
submit2 = st.button(input2)
input3 = "what is AI?"
submit3 = st.button(input3)
input4 = "what is ML?"
submit4 = st.button(input4)
input5 = "what is Data Science?"
submit5 = st.button(input5)

if submit or submit1 or submit2 or submit3 or submit4 or submit5:
    response = my_output(input)
    st.subheader("Response------------------>")
    st.write(response)