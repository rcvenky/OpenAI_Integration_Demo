from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI()
#client=OpenAI(API_KEY="<Your Key>")
#client=OpenAI(os.getenv(("TEST_API_KEY"))
response = client.responses.create(
    model="gpt-5-nano",
    input="write a poen on genai ?"
)
print(response.output_text)