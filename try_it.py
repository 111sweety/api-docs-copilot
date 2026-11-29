from dotenv import load_dotenv
from copilot.llm import get_client, chat_turn, ask
load_dotenv()

client = get_client()
history = []

reply,history = chat_turn(client, history, "What is rest api ?")
print(reply)
reply,history = chat_turn(client, history, "Give me a one line example")
print(reply)

