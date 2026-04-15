from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import json
from dotenv import load_dotenv
from datetime import datetime
from datetime import datetime


load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

prompt = PromptTemplate.from_template("""
Extract CRM interaction details.

STRICT RULES:
- Return ONLY JSON
- No explanation
- All keys must exist
- If missing, use ""

Keys:
hcpName, interactionType, date, time, attendees, topics, sentiment, outcomes, followUps

Text:
{input}
""")

chain = prompt | llm


def format_time(time_str):
    try:
        return datetime.strptime(time_str, "%I %p").strftime("%H:%M")
    except:
        return ""

def format_date(date_str):
    try:
        return datetime.strptime(date_str, "%d %B").replace(year=2026).strftime("%Y-%m-%d")
    except:
        return ""
    
def normalize_sentiment(sentiment):
    sentiment = sentiment.lower()

    if sentiment in ["happy", "positive", "good", "satisfied"]:
        return "Positive"
    elif sentiment in ["bad", "negative", "angry", "unhappy"]:
        return "Negative"
    else:
        return "Neutral"
    



def run_agent(query):
    response = chain.invoke({"input": query})

    content = response.content.strip()

    try:
        data = json.loads(content)
    except:
        print("❌ JSON ERROR:", content)
        data = {
            "hcpName": "",
            "interactionType": "",
            "date": "",
            "time": "",
            "attendees": "",
            "topics": "",
            "sentiment": "",
            "outcomes": "",
            "followUps": ""
        }

    # Fix time
    if data.get("time"):
        data["time"] = format_time(data["time"])

   # ✅ Fix date
    if data.get("date"):
       data["date"] = format_date(data["date"])

    # ✅ Fix sentiment
    if data.get("sentiment"):
        data["sentiment"] = normalize_sentiment(data["sentiment"])

    return data