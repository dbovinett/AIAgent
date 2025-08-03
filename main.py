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
from functions.call_function import call_function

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
    for i in range(20):
        try:
            response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, 
                                                        config=types.GenerateContentConfig(
                                                        tools=[available_functions], 
                                                        system_instruction=system_prompt) ) 
            for candidate in response.candidates:
                messages.append(candidate.content)

            if response.function_calls:
                for function in response.function_calls:
                    #print(f"Calling function: {function.name}({function.args})")
                    function_call_part = types.FunctionCall(name=function.name, args=function.args)
                    result = call_function(function_call_part, verbose=args.verbose)
                    response_data = result.parts[0].function_response.response
                    messages.append(types.Content(
                        role="tool",
                        parts=[result.parts[0]]
                    ))
                    
                    if "error" in response_data:
                        raise NameError(f"Function named {function.name} is invalid.")
                    elif args.verbose:
                        print(f"-> {result.parts[0].function_response.response}")
                        
            elif response.text:
                print(response.text)
                break
        except Exception as e:
            print(f"An error occurred: {e}")
            break
    
    if(args.verbose):
        print(f"User prompt: {args.prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()
