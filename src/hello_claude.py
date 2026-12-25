from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=300,
    messages=[
        {"role": "user", "content": "In one sentence, what is an orphaned IT asset"}
    ],
)

for block in message.content:
    if block.type == "text":
        print(block.text)

print(message.usage)