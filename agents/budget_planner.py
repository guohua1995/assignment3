from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from tools.travel_tools import fetch_sample_flights
from utils import debug

def budget_planner(state):
    debug("Budget Planner: Starting")
    user_input = state.get("user_intent", "")
    
    # LLM response
    system_prompt = "You are a travel budget planning agent. Suggest budgets for trips. DO NOT give any other information such as any advice or itinerary plans."
    user_prompt = f"User input: {user_input}"
    try:
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=1)
        response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ])
        output = str(response.content)
    except Exception as e:
        output = "Suggested budget: $1000 (fallback)"
        debug(f"Budget Planner LLM error: {e}")
    
    state["messages"].append({"role": "budget_planner", "content": output})
    debug(f"Budget Planner: Output -> {output}")
    return state