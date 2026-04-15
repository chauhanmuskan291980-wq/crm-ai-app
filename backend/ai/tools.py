from typing import Dict

# ✅ Tool 1: Log Interaction
def log_interaction_tool(data: Dict):
    return data

# ✅ Tool 2: Edit Interaction
def edit_interaction_tool(data: Dict):
    # only return non-empty values
    return {k: v for k, v in data.items() if v != ""}

# ✅ Tool 3: Suggest Followups
def suggest_followups_tool(data: Dict):
    return {
        "suggestions": [
            "Schedule follow-up meeting",
            "Send product brochure"
        ]
    }

# ✅ Tool 4: Sentiment
def sentiment_tool(data: Dict):
    return {"sentiment": data.get("sentiment", "Neutral")}

# ✅ Tool 5: Summary
def summary_tool(data: Dict):
    return {"summary": data.get("topics", "")}