import os
from dotenv import load_dotenv
from google import genai
import sys
import argparse
from google.genai import types
from config import system_prompt

parser = argparse.ArgumentParser()
parser.add_argument('prompt', help='The prompt to send to the AI model')
parser.add_argument('-v', '--verbose', action='store_true')
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def main():
    #print("Hello from aiagent!")
    if(not args.prompt):
        print("Usage: python main.py <prompt>")
        sys.exit(1)
    messages = [
    types.Content(role="user", parts=[types.Part(text=args.prompt)]),
    ]
    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, config=types.GenerateContentConfig(system_instruction=system_prompt) )
    print(response.text)
    if(args.verbose):
        print(f"User prompt: {args.prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()
