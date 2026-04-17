from langgraph.graph import StateGraph
from app.agent.tools import *
from app.agent.llm import get_llm

def build_graph(db):

    llm = get_llm()

    def process_input(state):
        text = state["input"]

        summary = summarize_tool(llm, text)
        sentiment = sentiment_tool(llm, text)
        followup = followup_tool(llm, text)

        structured = {
            "hcp_name": "Dr. Unknown",
            "interaction_type": "Meeting",
            "summary": summary,
            "sentiment": sentiment
        }

        return {
            "structured_data": structured,
            "followup": followup
        }

    graph = StateGraph(dict)

    graph.add_node("process", process_input)
    graph.add_node("log", lambda s: log_interaction_tool(s, db))

    graph.set_entry_point("process")
    graph.add_edge("process", "log")

    return graph.compile()