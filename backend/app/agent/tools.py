from app.models import Interaction

# 1. Log Interaction
def log_interaction_tool(state, db):
    data = state["structured_data"]

    interaction = Interaction(
        hcp_name=data["hcp_name"],
        interaction_type=data["interaction_type"],
        summary=data["summary"],
        sentiment=data["sentiment"]
    )
    db.add(interaction)
    db.commit()

    return {"status": "logged"}


# 2. Edit Interaction
def edit_interaction_tool(state, db):
    interaction = db.query(Interaction).filter_by(id=state["id"]).first()
    if interaction:
        interaction.summary = state["new_summary"]
        db.commit()
    return {"status": "updated"}


# 3. Summarization
def summarize_tool(llm, text):
    prompt = f"Summarize this doctor interaction:\n{text}"
    return llm.invoke(prompt).content


# 4. Sentiment
def sentiment_tool(llm, text):
    prompt = f"Classify sentiment (Positive/Neutral/Negative):\n{text}"
    return llm.invoke(prompt).content


# 5. Follow-up
def followup_tool(llm, text):
    prompt = f"Suggest follow-up action:\n{text}"
    return llm.invoke(prompt).content