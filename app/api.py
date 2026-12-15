import asyncio
import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from agents import Agent, Runner, function_tool

from app.config import MODEL
from src.tools import calculate_statistics


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Agentic AI Data Analyst",
    version="1.0.0"
)


@function_tool
def statistics(column: str) -> dict:
    """Calculate descriptive statistics for a dataset column."""

    return calculate_statistics(column)


agent = Agent(
    name="Data Analyst",
    model=MODEL,
    instructions="""
    Analyze the available dataset.
    Use tools for numerical calculations.
    Never invent results.
    """,
    tools=[statistics]
)


class AskRequest(BaseModel):

    question: str = Field(
        min_length=3,
        max_length=3000
    )


class AskResponse(BaseModel):

    answer: str


@app.get("/health")
async def health():

    return {
        "status": "ok"
    }


@app.post("/ask", response_model=AskResponse)
async def ask(request: AskRequest):

    try:

        result = await asyncio.wait_for(

            Runner.run(
                agent,
                request.question,
                max_turns=8
            ),

            timeout=60
        )

        return AskResponse(
            answer=str(result.final_output)
        )

    except TimeoutError:

        raise HTTPException(
            status_code=504,
            detail="Agent execution timed out."
        )

    except Exception:

        logger.exception("Agent execution failed")

        raise HTTPException(
            status_code=502,
            detail="Agent execution failed."
        )