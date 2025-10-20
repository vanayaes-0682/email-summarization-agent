from huggingface_hub import InferenceClient
import os
from dotenv import load_dotenv

load_dotenv()
hf_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
client = InferenceClient(token=hf_token)

prompt = "Summarize: I have a meeting at 3pm about project plans."
response = client.text_generation(model="microsoft/DialoGPT-medium", prompt=prompt)
print(response)
