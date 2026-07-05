import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("NVIDIA_API_KEY")
)

try:
    models = client.models.list()

    print("Available models:")
    for model in models.data:
        print(model.id)

except Exception as e:
    print(e)