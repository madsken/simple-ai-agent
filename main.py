import sys
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

from prompts import system_prompt
from call_function import call_function, available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
model = "gemini-2.0-flash-001"

def main():

    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)
    
    if not args:
        print("bd-agent")
        print('\nUsage: python main.py "your_prompt_here"')
        print('\nOption: --verbose:')
        print('python main.py "your_prompt_here" --verbose')
        sys.exit(1)
    
    user_prompt = " ".join(args)
    if "--verbose" in user_prompt:
        verbose = True
        user_prompt = user_prompt.replace(" --verbose", "")


    message = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]


    for _ in range(0, 20):
        response = get_content(client, message, available_functions)
        if not response.function_calls:
            print("Response:")
            print(response.text)
            break
        
        for candidate in response.candidates:
            message.append(candidate.content)


        response_function_call = response.function_calls
        function_responses = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose)
            if (
                not function_call_result.parts
                or not function_call_result.parts[0].function_response
            ):
                raise Exception("empty function call result")
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            function_responses.append(function_call_result.parts[0])
            message.append(types.Content(role="tool", parts=function_call_result.parts))

        if not function_responses:
            raise Exception("no function responses generated, exiting.")

        if verbose:
            metadata = response.usage_metadata
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {metadata.prompt_token_count}")
            print(f"Response tokens: {metadata.candidates_token_count}")

def get_content(client, messages, available_functions):
    response = client.models.generate_content(
        model=model, 
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
            )
    )
    
    return response



if __name__ == "__main__":
    main()
