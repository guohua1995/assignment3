from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from state import State
from nodes import human_node, check_exit_condition, agent_node, summarizer_node

load_dotenv(override=True)

def build_graph():
    builder = StateGraph(State)

    # Nodes
    builder.add_node("human", human_node)
    builder.add_node("coordinator_agent", agent_node)
    builder.add_node("summarizer", summarizer_node)

    # Edges
    builder.add_edge(START, "human")
    builder.add_conditional_edges("human", check_exit_condition, {
        "coordinator_agent": "coordinator_agent"
    })
    # Coordinator agent always goes to summarizer
    builder.add_edge("coordinator_agent", "summarizer")

    # Summarizer always goes to end
    builder.add_edge("summarizer", END)
    
    return builder.compile()

def main():
    print("=== TRAVEL PLANNING ASSISTANT ===")
    print("Type 'exit' to finish.\n")

    graph = build_graph()
    print(graph.get_graph().draw_ascii())

    initial_state = State(messages=[], volley_msg_left=3, next_speaker="human")

    try:
        graph.invoke(initial_state)
    except KeyboardInterrupt:
        print("\nConversation interrupted.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Ending conversation...")

if __name__ == "__main__":
    main()