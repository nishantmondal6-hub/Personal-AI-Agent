from langgraph.graph import START, END, StateGraph
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict
from fastapi import FastAPI




load_dotenv()

app = FastAPI()


llm = ChatGroq(
    model = "openai/gpt-oss-20b"
)


class Bot(TypedDict):
    message: str
    response: str

def AI(state: Bot):
    msg = state["message"]
    result = llm.invoke(msg)

    return {
        "response": result.content
    }


build = StateGraph(Bot)

build.add_node("AI", AI)
build.add_edge(START, "AI")
build.add_edge("AI", END)


graph = build.compile()




@app.post("/")
def chat(message: str):
    result = graph.invoke({
        "message": message
    })

    return{ "response": result["response"] }

