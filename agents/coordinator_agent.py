from agents.budget_planner import budget_planner
from agents.itinerary_planner import itinerary_planner
from agents.advisor_agent import advisor_agent
from agents.summarizer import summarizer
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from utils import debug

def coordinator_agent(state):
    debug("Coordinator: Starting agent coordination")

    # Prepare conversation history
    messages = state.get("messages", [])
    conversation_text = "\n".join([msg.get("content", "") for msg in messages])

    system_prompt = """ 
    You are a coordinator for multiple travel planning agents.
    Available agents: budget_planner, itinerary_planner, advisor_agent
    Your goal is to gather enough information from these agents to answer the user's request.
    Pick the most relevant agent to respond next based on user input.
    Once sufficient information is collected, respond with stop.
    Respond ONLY with one of: budget_planner, itinerary_planner, advisor_agent, stop.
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

    except Exception as e:
        debug(f"LLM error, random selection: {selected_agent} ({e})", "COORDINATOR")

    # Update volley count
    volley_left = state.get("volley_msg_left", 3)
    state["volley_msg_left"] = volley_left - 1
    state["next_speaker"] = selected_agent

    # Route to agent
    if selected_agent == "budget_planner":
        state = budget_planner(state)
    elif selected_agent == "itinerary_planner":
        state = itinerary_planner(state)
    elif selected_agent == "advisor_agent":
        state = advisor_agent(state)
    
    # Recurse if volleys remain
    if state["volley_msg_left"] > 0 and selected_agent in ["budget_planner", "itinerary_planner", "advisor_agent"]:
        debug("Coordinator: Continuing to gather info", "COORDINATOR")
        return coordinator_agent(state)
    
    # End coordination
    debug("Coordinator: Coordination ended", "COORDINATOR")
    return state