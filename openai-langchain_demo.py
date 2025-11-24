from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
response = ChatOpenAI(model="gpt-5-nano").invoke("What is the Capital of India ?")
#response = ChatOpenAI(model="gpt-5-nano",api_key="<Your API Key>").invoke("What is the Capital of India ?")
#print(response)
print(response.content)