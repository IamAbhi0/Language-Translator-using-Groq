from langchain_groq import  ChatGroq

from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv

from fastapi import FastAPI

load_dotenv()

from langserve import add_routes

import uvicorn

import os

import streamlit as st

os.environ["Groq_key"]=os.getenv("Groq_Api")

model=ChatGroq(
    model="gemma2-9b-It",
    groq_api_key=os.environ["Groq_key"]
)

instruction="Translate the given text to {language}"

prompt=ChatPromptTemplate.from_messages(
   [ ("system",instruction),
    ("user","{input}")]
)

parser=StrOutputParser()


chain=prompt|model|parser

app=FastAPI(
    title="Langchain Server",
    version="1.0",
    description="A simple Groq based translator")

add_routes(
    app,
    chain,
    path="/chain"
)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)

# uvicorn.run(app,host="localhost")













# st.title("Your Translator Buddy..")

# # lang=st.text_input("In which language you want to convert text?")

# lang = st.selectbox(
#     "Choose your translation language",
#     ["Hindi", "Germany", "French"]
# )
# text=st.text_input("Give your text")

# if text and lang:
#     responce=chain.invoke({"language":lang,"input":text})

#     st.markdown("<p style='color:gold;'>Your Responce : </p>", unsafe_allow_html=True)
#     st.markdown(f"<p style='color:gold;'>{responce}</p>", unsafe_allow_html=True)