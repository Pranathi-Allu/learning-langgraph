# loops
# automatic higher or lower game

from langgraph.graph import StateGraph,END
from typing import TypedDict, List
import random

class AgentState(TypedDict):
  player_name: str
  guesses: List[int]
  attempts: int
  secret_number: int
  lower_bound: int
  upper_bound: int
  hint: str

def setup_node(state: AgentState)-> AgentState:
  state["player_name"] = f'Hi {state['player_name']}! Welcome to guessing game.'
  state['guesses']=[]
  state['attempts']=0
  state['secret_number']= random.randint(1,20)
  state['lower_bound']=1
  state['upper_bound']=20
  state['hint'] = f" Your game has started! Try to guess the number"
  print(f"{state['player_name']} The game has begun. I'm thinking of a number between 1 and 20")
  return state

def guess_node(state: AgentState)-> AgentState:
  """generate a guess based on the previous hints"""
  
  possible_guesses = [i for i in range(state['lower_bound'],state['upper_bound']+1) if i not in state['guesses']]
  
  if possible_guesses:
    guess = random.choice(possible_guesses) 
  else:
    guess = random.randint(state['lower_bound'],state['upper_bound'])
  
  state['guesses'].append(guess)
  state['attempts'] += 1
  print(f"Attempt {state['attempts']}: Guessing {guess} (Current range: {state['lower_bound']}-{state['upper_bound']})")
  
  return state

def hint_node(state: AgentState)-> AgentState:
  latest_guess = state['guesses'][-1]
  target = state['secret_number']
  
  if latest_guess<target:
    state["hint"] = f"Your guess is too low! Think higher number"
    state['lower_bound'] = max(state['lower_bound'],latest_guess+1)
    print(f"Hint {state['hint']}")
    
  if latest_guess>target:
    state["hint"] = f"Your guess is too high! Think lower number"
    state['upper_bound'] = max(state['upper_bound'],latest_guess-1)
    print(f"Hint {state['hint']}")
    
  else:
    state['hint']= f"Correct! You guessed the correct number {target} in {state['attempts']} attempts"
    print(f"Success! {state['hint']}") 
    
def should_continue(state: AgentState)-> AgentState:
  latest_guess = state["guesses"][-1]
  if latest_guess == state["secret_number"]:
      print(f"GAME OVER: Number found!")
      return "end"
  elif state["attempts"] >= 7:
      print(f"GAME OVER: Maximum attempts reached! The number was {state['secret_number']}")
      return "end"
  else:
      print(f"CONTINUING: {state['attempts']}/7 attempts used")
      return "continue"
      
graph = StateGraph(AgentState)
graph.add_node("setup",setup_node)
graph.add_node("guess",guess_node)
graph.add_node("hint",hint_node)

graph.set_entry_point("setup")
graph.add_edge("setup","guess")
graph.add_edge("guess","hint")

graph.add_conditional_edges(
  "hint",
  should_continue,
  {
    # edge:node
    "continue":"guess",
    "end":END
  }
)
app = graph.compile()
res = app.invoke({"player_name":"Pranathi","guesses":[],"attempts":0,"lower_bound":1,"upper_bound":20})
print(res)
    