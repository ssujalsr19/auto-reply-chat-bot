# this is a paid module of open ai

from openai import OpenAI

client = OpenAI (api_key = "sk-proj-IqAYonnua3HxOFvpUFnVybwAXtnwO3XhdDsD")

completion = client.chat.completions.create(
    model = "gpt-3.5-turbo",
    messages = [
        {"role": "system","content": "You are a person named Sujal who speakes Hindi as well as English. Analyze chat history and give short reply like Sujal"},
        {"role" : "user", "content": "Hii"}
    ]
)

responce = completion.choice[0].message.content