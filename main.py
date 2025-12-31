import os,argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions,call_function


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError('No api key found!')
    client = genai.Client(api_key=api_key)
    if args.verbose:
        print("User prompt: ", args.user_prompt)
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
        )
        # Append all candidates to conversation history
        for candidate in response.candidates:
            messages.append(candidate.content)
        
        if response.usage_metadata != None:
            if args.verbose:
                print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
                print("Response tokens: ", response.usage_metadata.candidates_token_count)
        
        if response.usage_metadata == None:
            raise RuntimeError("Failed API request!")
        
        if response.function_calls:
            function_parts = []
            for call in response.function_calls:
                function_call_result = call_function(call)
                if not function_call_result or not hasattr(function_call_result, 'parts') or not function_call_result.parts:
                    raise Exception("Invalid function call result: no parts")
                part = function_call_result.parts[0]
                if not hasattr(part, 'function_response') or part.function_response is None:
                    raise Exception("Invalid function response: function_response is None")
                if part.function_response.response is None:
                    raise Exception("Invalid function response: response is None")
                function_parts.append(part)
                if args.verbose:
                    print(f"-> {part.function_response.response}")
            
            messages.append(types.Content(role="user", parts=function_parts))
        else:
            print(response.text)
            break
    else:
        print("Error: Maximum iterations reached without a final response.")
        exit(1)

if __name__ == "__main__":
    main()