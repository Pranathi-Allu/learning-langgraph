# Multiple input graphs
# pass a single list of integers along with name and an operation. If the operation is "+" add the elements, if the operation is "*" then multiply the elements -> all within the same node

from langgraph.graph import StateGraph
from typing import TypedDict,List

class AgentState(TypedDict):
  integers: List[int]
  name:str
  operation:str
  result:str
  
def calculation(state: AgentState)->AgentState:
  if state['operation']=="+":
    state['result'] = f"Hi {state['name']} , your answer is {sum(state['integers'])}"
    
  if state['operation']=="*":
    mul=1
    for i in state['integers']:
      mul = mul*i
    state['result'] = f"Hi {state['name']} , your answer is {mul}"
    
  return state

graph = StateGraph(AgentState)
graph.add_node("processor",calculation)
graph.set_entry_point("processor")
graph.set_finish_point("processor")

app = graph.compile()
result = app.invoke({'integers':[1,2,3,4], 'name':"Pranathi", 'operation':"*"})
print(result)  