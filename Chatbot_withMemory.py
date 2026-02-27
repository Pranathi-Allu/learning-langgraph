from langchain_core.messages import HumanMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph,START,END
from typing import TypedDict,List,Union
from dotenv import load_dotenv
import os

load_dotenv()

class AgentState(TypedDict):
  messages : List[Union[HumanMessage,AIMessage]]
  
llm = ChatGoogleGenerativeAI(
  model="gemini-2.5-flash",
  api_key=os.getenv("GEMINI_API_KEY")
)

def process(state: AgentState)->AgentState:
  response = llm.invoke(state["messages"])
  
  state["messages"].append(AIMessage(response.content))
  print(f"\nAI: {response.content}")
  return state

graph = StateGraph(AgentState)
graph.add_node("process",process)
graph.add_edge(START,"process")
graph.add_edge("process",END)

agent = graph.compile()

user_input = input("Enter: ")
conversation_history = []

while user_input!="exit":
  conversation_history.append(HumanMessage(user_input))
  result = agent.invoke({"messages": conversation_history})
  
  conversation_history = result["messages"]
  user_input = input("Enter: ")
  
# storing message history in a txt file
with open("logging.txt","w") as file:
  file.write("Your Conversation log:\n")
  
  for message in conversation_history:
    if isinstance(message,HumanMessage):
      file.write(f"You: {message.content}\n")
    elif isinstance(message,AIMessage):
      file.write(f"AI: {message.content}\n")
      
  file.write("End of conversation history")
  
print("Conversation saved to logging.txt")