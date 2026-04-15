from  .test_llm import llm
from .prompts import extract_prompt
import json

def run_agent(query):
    prompt = extract_prompt(query)
    response = llm.invoke(prompt)

    try:
        content = response.content.strip()

        # clean markdown if exists
        if "```" in content:
            content = content.split("```")[1]

        data = json.loads(content)
        return data

    except Exception as e:
        print("AI Error:", e)
        return {"error": "Invalid AI response"}