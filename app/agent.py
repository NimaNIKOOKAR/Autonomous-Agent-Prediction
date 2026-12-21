from google.genai import types

from app.config import client, MODEL
from app.tools.data_tools import (
    calculate_mean,
    calculate_std,
    calculate_percentage
)


response = client.models.generate_content(
    model=MODEL,

    contents="""
    Calculate the mean and standard deviation of
    these numbers: 10, 20, 30, 40, 50.
    """,

    config=types.GenerateContentConfig(

        system_instruction=(
            "You are a mathematical assistant. "
            "Use the available tools for calculations."
        ),

        tools=[
            calculate_mean,
            calculate_std,
            calculate_percentage
        ],

        automatic_function_calling=
            types.AutomaticFunctionCallingConfig(
                maximum_remote_calls=5
            )
    )
)

print(response.text)