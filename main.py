import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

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

    response = get_content(client, message)
    print("Response: ")
    print(response.text)

    if verbose:
        metadata = response.usage_metadata
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")

def get_content(client, messages):
    response = client.models.generate_content(
        model=model, 
        contents=messages
    )
    return response

if __name__ == "__main__":
    main()
