from typing import TypedDict
from langgraph.graph import StateGraph

class first_agent_state(TypedDict):
    name : str

def first_node(state : first_agent_state)->first_agent_state:
    ''' this node will add a string to the name state'''
    
    state["name"] = state["name"] + ", you are doing an amazing job learning langgraph"
    return state


graph=StateGraph(first_agent_state)

graph.add_node("first_node",first_node)

graph.set_entry_point("first_node")

graph.set_finish_point("first_node")

app=graph.compile()

result=app.invoke({"name" : "bob"})

print(result["name"])
    
    