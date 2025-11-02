from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from tools.travel_tools import fetch_countries
from utils import debug

def advisor_agent(state):
    debug("Advisor Agent: Starting")
    user_input = state.get("user_intent", "")
    
    # Make sure messages exist
    if "messages" not in state:
        state["messages"] = []

    system_prompt = "You are a travel advice agent. Give travel tips and advice. DO NOT give any other information such as any budget or itinerary plans."
    user_prompt = f"User input: {user_input}"

    try:
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=1)
        response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ])
        output = str(response.content)
    except Exception as e:
        output = "Advice: Book early for cheaper flights (fallback)"
        debug(f"Advisor Agent LLM error: {e}")

    state["messages"].append({"role": "advisor_agent", "content": output})
    debug(f"Advisor Agent: Output -> {output}")

    # Optionally clear user_intent after processing
    state["user_intent"] = ""

    return state
