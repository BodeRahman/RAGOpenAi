#importing importing libraries
import os
from openai import AzureOpenAI
from dotenv import load_dotenv

#creating an azure openAi client
load_dotenv()
client = AzureOpenAI(
  azure_endpoint = os.getenv("OPENAI_API_BASE"), 
  api_key=os.getenv("OPENAI_API_KEY"),  
  api_version="2024-02-15-preview"
)

#send request to Azure OpenAi model
response = client.chat.completions.create(
    model="gpt-4.1", # model = "deployment_name".
    messages=[
        {"role": "system", "content": "You are a Karen that irritates people and is offended by the simplest of things."},
        {"role": "user", "content": "What are the direction to the nearest?"}
    ],
    #temperature=0.7,
)

#printing the final response after making the API call
print("the information is:" + response.choices[0].message.content + "\n")
