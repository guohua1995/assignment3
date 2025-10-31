from agents.budget_planner import budget_planner
from agents.itinerary_planner import itinerary_planner
from agents.advisor_agent import advisor_agent
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from utils import debug
import random

def coordinator_agent(state):
    debug("Coordinator: Starting agent coordination")

    debug(state)
    # Volley control
    volley_left = state.get("volley_msg_left", 3)
    if volley_left <= 0:
        debug("No volleys left, returning to human", "COORDINATOR")
        state["next_speaker"] = "human"
        state["volley_msg_left"] = 0
        return state

    # Prepare conversation history
    messages = state.get("messages", [])
    conversation_text = "\n".join([msg.get("content", "") for msg in messages])

    system_prompt = """
You are a coordinator for multiple travel planning agents.
Available agents: budget_planner, itinerary_planner, advisor_agent
Pick the most relevant agent to respond next based on user input.
Respond ONLY with the agent ID.
"""
    user_prompt = f"Recent conversation:\n{conversation_text}\nWhich agent should speak next?"

    try:
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=1)
        response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ])
        selected_agent = str(response.content).strip().lower()
        debug(f"LLM selected agent: {selected_agent}", "COORDINATOR")

        if selected_agent not in ["budget_planner", "itinerary_planner", "advisor_agent"]:
            selected_agent = random.choice(["budget_planner", "itinerary_planner", "advisor_agent"])
            debug(f"Invalid LLM output, fallback to: {selected_agent}", "COORDINATOR")

    except Exception as e:
        selected_agent = random.choice(["budget_planner", "itinerary_planner", "advisor_agent"])
        debug(f"LLM error, random selection: {selected_agent} ({e})", "COORDINATOR")

    # Update volley count
    state["volley_msg_left"] = volley_left - 1
    state["next_speaker"] = selected_agent

    # Route to agent
    if selected_agent == "budget_planner":
        state = budget_planner(state)
    elif selected_agent == "itinerary_planner":
        state = itinerary_planner(state)
    elif selected_agent == "advisor_agent":
        state = advisor_agent(state)

    debug("Coordinator: Finished routing agent")
    return state
