# Create a personalized compliment agent
# Input: {"name":"Pranathi"}
# Output: "Bob,you're doing an amazing job learning LangGraph"

from langgraph.graph import StateGraph
from typing import TypedDict

class AgentState(TypedDict):
  name: str

# node funtion
def personalized_compliment(state: AgentState)->AgentState:
  return{
  'name': state['name'] + ", you're doing an amazing job learning LangGraph"
  }
  
  return state

graph = StateGraph(AgentState)
graph.add_node("person",personalized_compliment)
graph.set_entry_point("person")
graph.set_finish_point("person")

app = graph.compile()
result = app.invoke({"name":"Pranathi"})
print(result['name'])