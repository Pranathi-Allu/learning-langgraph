# Conditional graph
from langgraph.graph import StateGraph,START,END
from typing import TypedDict

class AgentState(TypedDict):
  number1: int
  operation: str
  number2: int
  number3: int
  operation2: str
  number4: int
  finalNumber1: int
  finalNumber2: int
  
def adder(state: AgentState)-> AgentState:
  state['finalNumber1'] = state['number1'] + state['number2']
  return state
def subtractor(state: AgentState)-> AgentState:
  state['finalNumber1'] = state['number1'] - state['number2']
  return state

def decide_next_node1(state: AgentState)-> AgentState:
  if state['operation']=="+":
    return "addition_operation"
  if state['operation']=="-":
    return "subtraction_operation"
  
def adder2(state: AgentState)-> AgentState:
  state['finalNumber2'] = state['number3'] + state['number4']
  return state
def subtractor2(state: AgentState)-> AgentState:
  state['finalNumber2'] = state['number3'] - state['number4']
  return state

def decide_next_node2(state: AgentState)-> AgentState:
  if state['operation2']=="+":
    return "addition_operation2"
  if state['operation2']=="-":
    return "subtraction_operation2"
  
graph = StateGraph(AgentState)
graph.add_node("add_node",adder)
graph.add_node("subtract_node",subtractor)
graph.add_node("router",lambda state:state)

graph.add_edge(START,"router")
graph.add_conditional_edges(
  "router",
  decide_next_node1,
  {
    # edge:node
    "addition_operation":"add_node",
    "subtraction_operation":"subtract_node"
  }
)

graph.add_node("add_node2",adder2)
graph.add_node("subtract_node2",subtractor2)
graph.add_node("router2",lambda state:state)

graph.add_edge("add_node","router2")
graph.add_edge("subtract_node","router2")
graph.add_conditional_edges(
  "router2",
  decide_next_node2,
  {
    # edge:node
    "addition_operation2":"add_node2",
    "subtraction_operation2":"subtract_node2"
  }
)

graph.add_edge("add_node2",END)
graph.add_edge("subtract_node2",END)

app = graph.compile()
result = app.invoke({"number1":10,"operation":"-","number2":5,"number3":7,"operation2":"+","number4":2})
print(result['finalNumber1'])
print(result['finalNumber2'])