import os
from dotenv import load_dotenv
from google import genai
import sys
import argparse
from google.genai import types
from config import system_prompt
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_file

parser = argparse.ArgumentParser()
parser.add_argument('prompt', help='The prompt to send to the AI model')
parser.add_argument('-v', '--verbose', action='store_true')
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

def main():
    #print("Hello from aiagent!")
    if(not args.prompt):
        print("Usage: python main.py <prompt>")
        sys.exit(1)
    messages = [
    types.Content(role="user", parts=[types.Part(text=args.prompt)]),
    ]
    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, 
                                                config=types.GenerateContentConfig(
                                                tools=[available_functions], 
                                                system_instruction=system_prompt) ) 
    print(response.text)
    for function in response.function_calls:
        print(f"Calling function: {function.name}({function.args})")

    if(args.verbose):
        print(f"User prompt: {args.prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()
