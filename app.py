import os
from openai import OpenAI
import anthropic
from dotenv import load_dotenv

load_dotenv()

openai_client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

anthropic__client =  anthropic(
   api_key=os.getenv("ANTHROPIC_API_KEY")
) 

PROMPT = "what do you understand by machine learning"

def ask_openai():
    response = openai_client.chat.completions.create(
        model= "gpt-4o-mini",
        temperature=0.1,
        messages=[
            {
                "role":"user",
                "content":PROMPT
            }

        ]
    )
    return response.choices[0].message.content
openai_response = ask_openai()
print("Response: ", openai_response)
