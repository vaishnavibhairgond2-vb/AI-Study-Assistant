from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

print("📚 Welcome to AI Study Assistant!")
print("Type 'exit' to quit.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Goodbye! 👋")
        break

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview",
        contents=question
    )

    print("\nAI:", response.text)
    print()