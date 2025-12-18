from openai import OpenAI

# Directly set your API key
client = OpenAI(api_key="input your API key here")

def ask_llm(question):
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or "gpt-3.5-turbo"
        messages=[{"role": "user", "content": question}]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    while True:
        user_question = input("Ask a question (or 'exit' to quit): ")
        if user_question.lower() == "exit":
            break
        answer = ask_llm(user_question)
        print("Answer:", answer)
