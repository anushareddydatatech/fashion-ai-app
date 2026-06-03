import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")

print("Loaded key preview:", repr(api_key[:15]))

client = OpenAI(api_key=api_key)

models = client.models.list()

print("API key is working")
print("First model:", models.data[0].id)