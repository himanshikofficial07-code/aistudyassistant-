from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=api_key)

system_prompt = """
You are a calm and structured study planning assistant.
When the user gives you a topic, respond with a study plan in this exact format:
1. A numbered list of 4 to 6 subtopics in a sensible learning order.
2. One short line under each subtopic describing what it covers.
Keep your entire response under 150 words.
Do not add long paragraphs of explanation, only the structured plan.
Do not make up fake statistics or sources, if unsure, say so plainly.
"""

messages = [
    {"role": "system", "content": system_prompt}
]

print("Welcome to your AI Study Assistant")
topic = input("What topic do you want to study today? ")

messages.append({"role": "user", "content": topic})

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=messages
)

reply = response.choices[0].message.content
print("\n" + reply + "\n")

messages.append({"role": "assistant", "content": reply})

question_count = 0

while True:
    user_input = input("Ask a follow up question, or type exit to quit: ")

    if user_input.lower() == "exit" or user_input.lower() == "quit":
        break

    question_count = question_count + 1
    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    reply = response.choices[0].message.content
    print("\n" + reply + "\n")

    messages.append({"role": "assistant", "content": reply})

print("Session summary")
print("Topic studied: " + topic)
print("Follow up questions asked: " + str(question_count))