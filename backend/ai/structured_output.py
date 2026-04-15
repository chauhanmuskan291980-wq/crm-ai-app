from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY")
)

query = "Met Dr Sharma today, discussed diabetes drug, follow up next week"

prompt = f"""
Extract structured CRM interaction data from this:

{query}

Return ONLY JSON in this format:
{{
  "hcpName": "",
  "interactionType": "",
  "topics": "",
  "followUps": ""
}}
"""

response = llm.invoke(prompt)
print(response.content)