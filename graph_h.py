from langgraph.graph import START,END,StateGraph
from agents import retriver_call,duck_duck_go_search,optimize_query,route_search,human_feedback,review_router
from langgraph.checkpoint.memory import MemorySaver






from typing import TypedDict,List,Optional

class RagState(TypedDict):
    query:str
    refined:str
    rag_output:List[str]
    web_result:Optional[str]
    source:str
    final:str
    decision:str
    feedback:str
    
    


state_graph = StateGraph(RagState)
state_graph.add_node("Ingest",optimize_query)
state_graph.add_node("human_feedback",human_feedback)
state_graph.add_node("Refine",retriver_call)
state_graph.add_node("Decider",route_search)
state_graph.add_node("Retrieve",duck_duck_go_search)






state_graph.add_edge(START,"Ingest")
state_graph.add_edge("Ingest","Refine")
state_graph.add_edge("Refine","Decider")
state_graph.add_conditional_edges("Decider",lambda state:state['source'],{"duck_duck_go":"Retrieve","knowledge_base":END },
                                  )
state_graph.add_edge("Retrieve","human_feedback")
state_graph.add_conditional_edges("human_feedback",review_router,lambda state:state['feedback'],{"yes":END,"no":"Retrieve"},)  

app=state_graph.compile()





if __name__ == "__main__":
    result=app.invoke({"query":"what is rag"})
    print(result['final'])