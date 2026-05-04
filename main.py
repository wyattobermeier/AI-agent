import sys
from function_calls import available_functions, call_function
from prompts import system_prompt
from google.genai import types
import argparse
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
	raise RuntimeError("API key not found")
client = genai.Client(api_key=api_key)
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
for _ in range(20):
	response = client.models.generate_content(model="gemini-2.5-flash", contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))
	if response.candidates:
		for c in response.candidates:
			messages.append(c.content)
	if not response.function_calls:
		print(response.text)
		break
	if args.verbose == True:
		x = response.usage_metadata.prompt_token_count
		y = response.usage_metadata.candidates_token_count
		print(f"User prompt: {args.user_prompt}")
		print(f"Prompt tokens: {x}")
		print(f"Response tokens: {y}")
	if not response.function_calls == None:
		function_responses = []
		for f in response.function_calls:
			function_call_result = call_function(f, args.verbose)
			if not function_call_result.parts:
				raise Exception("no parts in function call result")
			if function_call_result.parts[0].function_response == None:
				raise Exception("no function response")
			if function_call_result.parts[0].function_response.response == None:
        	                raise Exception("no response in the function response")
			function_responses.append(function_call_result.parts[0])
			if args.verbose:
				print(f"-> {function_call_result.parts[0].function_response.response}")
		messages.append(types.Content(role="user", parts=function_responses))
else:
	print("maximum number of iterations reached")
	sys.exit(1)
