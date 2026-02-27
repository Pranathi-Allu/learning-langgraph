from langgraph.graph import StateGraph
from typing import TypedDict

# state of a node,node function

# state -> data passed between nodes
class AgentState(TypedDict):
  message: str

# NODE FUNCTION 
def greet_message(state: AgentState) -> AgentState:
  state['message'] = "Hey Hello "+ state['message'] + " Welcome to LangGraph"
  return state

# Graph -> StateGraph
graph = StateGraph(AgentState)

# adding node
graph.add_node("greeter",greet_message)

# add start node and end node
graph.set_entry_point("greeter")
graph.set_finish_point("greeter")

app = graph.compile()

result = app.invoke({"message":"Pranathi"})
print(result)
print(result['message'])