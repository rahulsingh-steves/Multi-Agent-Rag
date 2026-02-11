from app import retriever_docs
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper

from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")






load_dotenv()

def optimize_query(state):
    """
    optimize the query for better search results
    """
    query = state["query"]
    optimized_query = f"Rewrite the following query in a concise and clear way and only return the rewritten query asit will be used for semantic search<query>: {query}"
    
    
    
    llm=ChatGroq(model="moonshotai/kimi-k2-instruct-0905", temperature=0) 
    answer=llm.invoke(optimized_query).content
    state["refined"] = answer
    return state



def retriver_call(state):
    docs = retriever_docs(state["refined"])
    state["rag_output"] = docs

    if not docs:
        state["final"] = ""
        return state

    context = "\n\n".join(
        d.page_content for d in docs[:3]
    )

    llm = ChatGroq(
        model="moonshotai/kimi-k2-instruct-0905",
        temperature=0.7   # NOW temperature matters
    )

    prompt = f"""
    You are an expert assistant.
    Answer the question using ONLY the context below.
    If the context does not contain the answer, respond with:
    "INSUFFICIENT_CONTEXT"

    Context:
    {context}

    Question:
    {state['query']}
    """

    state["final"] = llm.invoke(prompt).content
    return state


def human_feedback(state):
    feedback_res=state['final']
    if feedback_res=="yes":
        state['feedback']="yes"
       
    elif feedback_res=="no":
        state['feedback']="no"
    
    
    return state



def review_router(state):
    if state['decision']=="yes":
        state
    

def route_search(state):
    if "INSUFFICIENT_CONTEXT" in state["final"]:
        state["source"] = "duck_duck_go"
    else:
        state["source"] = "knowledge_base"
    return state




def duck_duck_go_search(state):
    
    """
    search for the answer using duck duck go , if answer is not found or it says don't know the answer """
    query = state["refined"]
   

    search = DuckDuckGoSearchAPIWrapper(region="de-de", time="d", max_results=2)

    

    final_result= search.run(query)
    state['final']=final_result
    return state




