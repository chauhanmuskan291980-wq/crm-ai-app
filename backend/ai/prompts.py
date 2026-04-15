def extract_prompt(query):
    return f"""
Extract structured CRM interaction data:

{query}

Return ONLY raw JSON (no explanation):

{{
  "hcpName": "",
  "interactionType": "Meeting",
  "topics": "",
  "followUps": ""
}}
"""