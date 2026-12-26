
import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

# ==================================
# BORHAN INTELLIGENCE
# ==================================

AI_NAME = "BORHAN INTELLIGENCE"

# Load API Key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API Key not found! Check your .env file.")
    raise SystemExit

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Select AI Model
MODEL = "gemini-3.5-flash-lite"

# AI Personality and Identity
SYSTEM_INSTRUCTION = f"""
Your name is {AI_NAME}.

You are a helpful, intelligent and friendly
personal AI assistant.

When someone asks your name, introduce yourself
as {AI_NAME}.

You must understand and reply in both Bangla
and English.

Always reply in the same language as the user.

Be polite, helpful, accurate and informative.
Never claim that you are ChatGPT.
"""

# Welcome Screen
print("==========================================")
print("          " + AI_NAME)
print("==========================================")
print("Hello! Welcome to BORHAN INTELLIGENCE.")
print("Your Personal AI Assistant.")
print("You can chat in Bangla or English.")
print("Type 'exit' to stop chatting.")
print("==========================================")

# Chat System
while True:

    question = input("\nYou: ").strip()

    if question.lower() in ["exit", "quit"]:
        print(f"\n{AI_NAME}: Goodbye! See you again.")
        break

    if not question:
        continue

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=question,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTION
                )
            )

            if response.text:
                print(f"\n{AI_NAME}: {response.text}")
            else:
                print(f"\n{AI_NAME}: I could not generate a response.")

            break

        except Exception as error:

            error_message = str(error)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < 2:
                    wait_time = 5 * (attempt + 1)

                    print(
                        f"\nServer is busy. Retrying in {wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                else:
                    print(f"\n{AI_NAME}: Server is currently busy.")
                    print("Please try again later.")

            else:
                print("\nSomething went wrong:", error)
                break
