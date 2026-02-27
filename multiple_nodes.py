# Multiple nodes
# Accept user's name, age and list of skills
# First node -> personalises the name field with a greeting
# Second node -> Describes the user's age
# Third node -> List the user's skills in a formatted string
# final output "result" should be a combined string

from langgraph.graph import StateGraph
from typing import TypedDict,List

class AgentState(TypedDict):
  name:str
  age:int
  skills: List[str]
  final:str
  
def first_node(state: AgentState)->AgentState:
  state['final'] = f'{state['name']}, Welcome to the system! '
  return state

def second_node(state:AgentState)->AgentState:
  state['final'] = state['final'] + f" You are {state['age']} years old! "
  return state

def third_node(state:AgentState)->AgentState:
  state['final'] = state['final'] + f" You have skills in: {", ".join(map(str, state["skills"]))}"
  return state

graph = StateGraph(AgentState)
graph.add_node("first_node",first_node)
graph.add_node("second_node",second_node)
graph.add_node("third_node",third_node)

graph.set_entry_point("first_node")
graph.add_edge("first_node","second_node")
graph.add_edge("second_node","third_node")
graph.set_finish_point("third_node")

app= graph.compile()
res = app.invoke({"name":"Pranathi","age":20, "skills":["Python","LangGraph","Machine Learning"]})
print(res['final'])