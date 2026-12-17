from langgraph.graph import START, END, StateGraph
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

class Bot(TypedDict):
    message: str
    response: str

def AI(state: Bot):
    msg = state["message"]
    return { "response":"user: "+ msg}

build = StateGraph(Bot)

build.add_node("AI", AI)
build.add_edge(START, "AI")
build.add_edge("AI", END)


app = build.compile()

llm = ChatGroq(
    model = "openai/gpt-oss-20b"
)
while True:
    message = input("enter msg:")
    result = llm.invoke(message)
    print("LLM:",result.content)

