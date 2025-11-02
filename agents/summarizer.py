from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from utils import debug

def summarizer(state):
    debug("Summarizer: Starting")
    messages = state.get("messages", [])
    if not messages:
        return "No messages to summarize."

    conversation_text = "\n".join([msg.get("content", "") for msg in messages])
    
    system_prompt = "You are a summarizer agent for information in the following conversation. Inform the user on a summary of the information provided. DO NOT provide other information."
    user_prompt = f"Conversation: {conversation_text}"
    try:
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=1)
        response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ])
        output = str(response.content)
    except Exception as e:
        debug(f"Summarizer LLM error: {e}")
    
    state["messages"].append({"role": "summarizer", "content": output})
    debug(f"Summarizer: Output -> {output}")
    return state