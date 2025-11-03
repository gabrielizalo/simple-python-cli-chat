# Imports
from openai import OpenAI
from dotenv import load_dotenv
from colorama import init, Fore, Style
import os

# Retrieve the environment variables and init colorama
init()
load_dotenv()
openai_api_key = os.environ.get('OPENAI_API_KEY')
openai_base_url = os.environ.get('HYPERSKILL_BASE_URL')

# Constants
OPENAI_TEMPERATURE = 0.5
OPENAI_SYSTEM_PROMPT = """You are a helpful assistant for a simple CLI chat application. 
  Respond with clear, concise text messages. Be creative and engaging with your answers!
  When the user wants to end the conversation (e.g., says 'goodbye', 'bye', 'quit', 'end'), 
  call the end_conversation function to gracefully terminate the chat."""
OPENAI_MODEL_35_TURBO = "gpt-3.5-turbo"
OPENAI_MODEL_4_TURBO = "gpt-4-turbo-preview"
OPENAI_MODELS = {
    OPENAI_MODEL_35_TURBO: {"input_cost": 0.0005 / 1000, "output_cost": 0.0015 / 1000},
    OPENAI_MODEL_4_TURBO: {"input_cost": 0.01 / 1000, "output_cost": 0.03 / 1000},
}
should_quit = False

# Functions
functions_list = [
    {
        "type": "function",
        "function": {
            "name": "end_conversation",
            "description": "End the conversation when the user wants to finish the chat"
        },
    }
]


def get_chat_completion(messages, tools=None, tool_choice="auto"):
    """
    Request a chat completion from OpenAI API.
    :param messages: Conversation history with role and content
    :param tools: Optional list of function definitions for tool calling
    :param tool_choice: How model should choose tools ("auto", "none", or specific) - optional
    :return: ChatCompletion: OpenAI API response object
    """
    return openai_client.chat.completions.create(
        model=OPENAI_MODEL_35_TURBO,
        messages=messages,
        temperature=OPENAI_TEMPERATURE,
        tools=tools,
        tool_choice=tool_choice
    )


def calculate_tokens_cost(model, chat):
    """
    Calculate the token usage cost for a chat completion.
    :param model: Model name as string
    :param chat: OpenAI API response object
    :return: Total cost in US dollars (float)
    """
    if model not in OPENAI_MODELS:
        raise ValueError(f"Model {model} is not supported.")

    model_costs = OPENAI_MODELS[model]
    input_tokens_cost = chat.usage.prompt_tokens * model_costs["input_cost"]
    output_tokens_cost = (
            chat.usage.completion_tokens * model_costs["output_cost"]
    )
    return input_tokens_cost + output_tokens_cost


def end_conversation():
    """
    End the conversation by setting the quit flag.
    Sets the global should_quit flag to True to terminate the chat loop.
    :return: None
    """
    global should_quit
    should_quit = True
    return


# Work
openai_client = OpenAI(api_key=openai_api_key, base_url=openai_base_url)
openai_messages = [
    {
        "role": "system",
        "content": OPENAI_SYSTEM_PROMPT
    }
]

while True:
    # User begins to chat
    user_message = input("Enter a message: ")
    openai_messages.append({
        "role": "user",
        "content": user_message
    })

    # Calling ChatGPT
    try:
        chat_completion = get_chat_completion(openai_messages, tools=functions_list)
    except Exception as e:
        print(f"Error communicating with OpenAI: {e}")
        continue

    # Validate if there is a function call
    if chat_completion.choices[0].message.tool_calls:
        tool_call = chat_completion.choices[0].message.tool_calls[0]
        if tool_call.function.name == "end_conversation":
            print(tool_call.id)
            end_conversation()

    # Get ChatGPT answer for user
    gpt_response = chat_completion.choices[0].message.content
    total_usage_costs = calculate_tokens_cost(OPENAI_MODEL_35_TURBO, chat_completion)

    # Adds ChatGPT answer to messages
    openai_messages.append({
        "role": "assistant",
        "content": gpt_response
    })

    # Finally
    print(f'{Fore.CYAN}You: {user_message}{Style.RESET_ALL}')
    print(f'{Fore.GREEN}Assistant: {gpt_response}{Style.RESET_ALL}')
    print(f'{Fore.YELLOW}Cost: ${total_usage_costs:.8f}{Style.RESET_ALL}')
    print()

    # Quit
    if should_quit:
        break
