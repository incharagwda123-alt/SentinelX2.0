import httpx
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from balancer import get_agent, agents

app = FastAPI(title="NasikoFlow Router")

app.add_middleware(CORSMiddleware, allow_origins=["*"],
    allow_methods=["*"], allow_headers=["*"])

strategy = "round_robin"  # default strategy

@app.get("/status")
def get_status():
    """Dashboard calls this to get live agent data."""
    return {"agents": agents, "strategy": strategy}

@app.post("/set-strategy/{name}")
def set_strategy(name: str):
    """Switch routing strategy live."""
    global strategy
    strategy = name
    return {"strategy": strategy}

@app.api_route("/route/{path:path}", methods=["GET", "POST"])
async def route_request(path: str, request: Request):
    """Forward any request to the best available agent."""
    agent = get_agent(strategy)
    agent["connections"] += 1
    try:
        body = await request.body()
        async with httpx.AsyncClient() as client:
            response = await client.request(
                method=request.method,
                url=f"{agent['url']}/{path}",
                content=body,
                headers=dict(request.headers),
                timeout=30.0
            )
        return response.json()
    finally:
        agent["connections"] -= 1