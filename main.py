import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from functions.call_function import available_functions, call_function


def generate_content(client, messages):
    print("Making an API call:")
    response = client.models.generate_content(model="gemini-2.5-flash",contents=messages,config=types.GenerateContentConfig(system_instruction=system_prompt,tools=[available_functions]))
    if(response == None):
        raise RuntimeError("Api call failed")
    return response

def main():
    # Parse User Input
    parser = argparse.ArgumentParser("Chatbot")
    parser.add_argument("user_prompt", type=str, help="Prompt used to call the AI chatbot")
    parser.add_argument("--verbose",action="store_true", help="Enable verbose output")
    args = parser.parse_args()


    # Import Environmental Variables
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("STARTUP: Api key failed to load")

    #Init variables
    client = genai.Client(api_key=api_key)
    prompt = args.user_prompt
    messages = [types.Content(role="user",parts=[types.Part(text=prompt)])]

    
    
    for _ in range(20):
        #Make the AI Call    
        response = generate_content(client,messages)
        if response.candidates != None and len(response.candidates)>0:
            for candidate in response.candidates:
                messages.append(candidate.content)

        #print call data
        if args.verbose:
            print("---Call Info-------------------------------------------------------------")
            print(f"User prompt: {prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")        

        #Print called functions
        func_calls = response.function_calls
        function_results = []
        if func_calls != None and len(func_calls) > 0:
            for function_call in func_calls:
                function_call_result = call_function(function_call,args.verbose)

                if function_call_result.parts == None or len(function_call_result.parts) < 1:
                    raise Exception(f"Function call Failed: {function_call.name}")
                
                if function_call_result.parts[0].function_response == None or function_call_result.parts[0].function_response.response == None:
                    raise Exception(f"Function Reponse Missing")
                
                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_results))
        else:
            #Print Response    
            print("---Response--------------------------------------------------------------")
            print(response.text)
            sys.exit(0)

    print("Error: Iteration limit reached")
    sys.exit(1)

    # After Response Logging



if __name__ == "__main__":
    main()

