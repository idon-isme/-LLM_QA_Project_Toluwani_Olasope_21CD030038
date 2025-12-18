import streamlit as st
from openai import OpenAI

client = OpenAI(api_key="Input your API key here")

st.title("LLM Q&A App")

user_question = st.text_input("Ask a question")

def ask_llm(question):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content

if user_question:
    answer = ask_llm(user_question)
    st.write(answer)
