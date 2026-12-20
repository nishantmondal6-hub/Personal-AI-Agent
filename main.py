from langgraph.graph import START, END, StateGraph
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware




load_dotenv()

app = FastAPI()

origins = ["http://127.0.0.1:5500"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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



@app.post("/chat")
async def home(request: Request):

    data = await request.json()

    result = graph.invoke({
        "message": data["message"]
    })

    return {
        "response": result["response"]

}