from state import State
from agents.coordinator_agent import coordinator_agent
from agents.summarizer import summarizer
from utils import debug

def human_node(state: State) -> State:
    debug("Human node: Awaiting user input")
    user_input = input("\nYou: ").strip()
    state["user_intent"] = user_input
    state["messages"] = state.get("messages", []) + [{"role": "user", "content": user_input}]
    state["next_speaker"] = "coordinator_agent"
    debug(f"Human node: Stored user input -> {user_input}")
    return state

def check_exit_condition(state: State):
    last_msg = state.get("messages", [])[-1]["content"] if state.get("messages") else ""
    if "exit" in last_msg.lower():
        debug("Exit condition met", "EXIT")
        return "exit"
    debug("Exit condition not met, proceeding to coordinator", "EXIT")
    return "coordinator_agent"

def agent_node(state: State) -> State:
    debug("Agent node: Calling coordinator agent")
    return coordinator_agent(state)

def summarizer_node(state: State) -> State:
    debug("Summarizer node: Calling summarizer")
    return summarizer(state)