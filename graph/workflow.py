from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from agents.stt_agent import transcribe_audio
from agents.summarizer_agent import summarize_meeting
from agents.action_agent import extract_actions
from langchain_google_genai import ChatGoogleGenerativeAI
from config import GEMINI_API_KEY
import time

# 1. Define the Shared State (The "Dashboard")
class AgentState(TypedDict):
    audio_path: str
    transcript: str
    summary: str
    actions: str
    status: str

def build_graph():
    # Initialize the LLM once for the graph
    llm = ChatGoogleGenerativeAI(google_api_key=GEMINI_API_KEY, model="gemini-2.5-flash")
    workflow = StateGraph(AgentState)

    # 2. Define Node Functions (The "Pit Crew")
    def stt_node(state: AgentState):
        print("---Transcribing Audio---")
        text = transcribe_audio(state["audio_path"])
        return {"transcript": text, "status": "transcribed"}

    def summarizer_node(state: AgentState):
        print("---Generating Summary---")
        summary = summarize_meeting(state["transcript"])
        # Wait 10 seconds to "reset" the per-minute quota
        print("🕒 Cooling down for 10 seconds...")
        time.sleep(16)
        return {"summary": summary}

    def action_node(state: AgentState):
        print("---Extracting Action Items---")
        actions = extract_actions(state["transcript"], llm)
        return {"actions": actions}

    # 3. Define the Flow (The "Race Track")
    workflow.add_node("STT", stt_node)
    workflow.add_node("SUMMARY", summarizer_node)
    workflow.add_node("ACTIONS", action_node)

    # Pure Agentic Routing
    workflow.set_entry_point("STT")
    workflow.add_edge("STT", "SUMMARY")
    workflow.add_edge("SUMMARY", "ACTIONS")
    workflow.add_edge("ACTIONS", END)

    return workflow.compile()