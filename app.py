import os
from groq import Groq  
from dotenv import load_dotenv  

load_dotenv() 
Groq_API_KEY = os.getenv("Groq_API_KEY") 

client = Groq(api_key=Groq_API_KEY )



user_prompt=""" 
translate this to  hindi : \n where are you going?,
"""

def language_translator(user_prompt):
    response=client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
          {"role":"user","content":user_prompt},
          
        ]
    )
    return response.choices[0].message.content
    #complete this function
output=language_translator(user_prompt)
print(output)    

