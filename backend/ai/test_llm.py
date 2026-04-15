from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",  # ✅ WORKING MODEL
    api_key=os.getenv("GROQ_API_KEY")
)

response = llm.invoke("Explain CRM in one line")
print(response.content)