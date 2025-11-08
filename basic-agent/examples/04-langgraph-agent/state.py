"""
State definition for the LangGraph Agent

LangGraph uses typed state to track conversation history and agent progress.
This provides structure and type safety compared to managing state manually.
"""

from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """
    State of the agent during execution.

    LangGraph passes this state between nodes, allowing each node to read
    and update the state as the agent progresses.

    Attributes:
        messages: Conversation history (uses add_messages reducer to append)
        step_count: Number of steps taken (for tracking and limits)
        max_steps: Maximum allowed steps (prevents infinite loops)
        error: Optional error message if something goes wrong
    """

    # Messages use a special reducer that appends new messages
    # instead of replacing the entire list
    messages: Annotated[Sequence[BaseMessage], add_messages]

    # Simple fields that get replaced on each update
    step_count: int
    max_steps: int
    error: str | None
