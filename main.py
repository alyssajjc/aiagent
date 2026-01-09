import argparse
import os
import call_function
from call_function import available_functions
from prompts import SYSTEM_PROMPT
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("api key not found")


    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    messages = messages[-10:]

    for _ in range(20):
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model='gemini-2.5-flash', contents=messages,
                                                  config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT, temperature=0,
                                                                                     tools=[available_functions]))
        for candidate in response.candidates:
            messages.append(candidate.content)

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        function_results = []
        if response.function_calls is not None:
            for call in response.function_calls:
                function_result = call_function.call_function(call)
                if len(function_result.parts) == 0:
                    raise Exception("parts is empty")
                if function_result.parts[0].function_response is None:
                    raise Exception("function response is None")
                if function_result.parts[0].function_response.response is None:
                    raise Exception("function response's response is None")
                function_results.append(function_result.parts[0])
                if args.verbose:
                    print(f"-> {function_result.parts[0].function_response.response}")
                messages.append(types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            return

    exit(1)



if __name__ == "__main__":
    main()
