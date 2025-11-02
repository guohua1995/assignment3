from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from utils import debug

def itinerary_planner(state):
    debug("Itinerary Planner: Starting")
    user_input = state.get("user_intent", "")
    
    system_prompt = "You are an itinerary planning agent. Suggest a travel itinerary. DO NOT give any other information such as any budget or advice."
    user_prompt = f"User input: {user_input}"
    try:
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=1)
        response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ])
        output = str(response.content)
    except Exception as e:
        output = "Suggested itinerary: Singapore 3 days (fallback)"
        debug(f"Itinerary Planner LLM error: {e}")
    
    state["messages"].append({"role": "itinerary_planner", "content": output})
    debug(f"Itinerary Planner: Output -> {output}")
    return state