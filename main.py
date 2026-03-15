import argparse
import os
import sys
from typing import Optional, cast

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from config import MAX_ITERS
from prompts import system_prompt


class Args(argparse.Namespace):
    user_prompt: str
    verbose: bool


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args: Args = cast(Args, parser.parse_args())
# Now we can access `args.user_prompt`


def generate_content(
    client: genai.Client,
    messages: list[types.Content],
    verbose: bool,
) -> Optional[str]:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    if not response.usage_metadata:
        raise RuntimeError("Gemini API response appears to be malformed")

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    ## not safer?
    # if response.candidates:
    #     candidates = response.candidates
    #     for candidate in candidates:
    #         if candidate.content is not None:
    #             messages.append(candidate.content)

    for candidate in response.candidates or []:
        if candidate.content is not None:
            messages.append(candidate.content)  # adding history from previous prompts

    if not response.function_calls:
        return response.text
        # return

    function_responses = []
    for function_call in response.function_calls:
        function_call_result = call_function(function_call, verbose)

        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
            or not function_call_result.parts[0].function_response.response
        ):
            raise RuntimeError(f"Empty function response for {function_call.name}")
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

        function_responses.append(function_call_result.parts[0])
    messages.append(
        types.Content(role="user", parts=function_responses)
    )  # giving the model the to see the results of the functions it calls


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    for _ in range(MAX_ITERS):
        try:
            final_response: Optional[str] = generate_content(
                client, messages, args.verbose
            )
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")

    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)


if __name__ == "__main__":
    main()
