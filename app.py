import streamlit as st
from langchain_openai import ChatOpenAI, OpenAI
import os
from apikey import apikey
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SimpleSequentialChain


os.environ['OPENAI_API_KEY']=apikey


st.title('😵😵‍💫 My LLM' )
prompt = st.text_input('Type in your prompt here')

title_template = PromptTemplate(input_variables=['topic'], 
                                template='write me a topic based on: {topic}')

script_template = PromptTemplate(input_variables=['title'], 
                                template='Write me a script based on this: {titile}')


llm=OpenAI(temperature=0.9)
title_chain = LLMChain(llm=llm, prompt=title_template, verbose=True)
script_chain = LLMChain(llm=llm, prompt=script_template, verbose=True)

if prompt:
    response = llm.invoke(prompt)
    st.write(response)
    