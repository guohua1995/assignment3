from typing import TypedDict, Optional, List, Dict

class State(TypedDict):
    """
    State for the LangGraph multi-agent system.
    Stores conversation history, turn control, and next speaker info.
    """
    messages: List[Dict[str, str]]  # List of message dicts, each: {"role": agent_or_user, "content": text}
    volley_msg_left: int            # Remaining agent responses before returning to human
    next_speaker: Optional[str]     # Which agent (or "human") speaks next
    user_intent: Optional[str]      # Last user input (optional but useful)