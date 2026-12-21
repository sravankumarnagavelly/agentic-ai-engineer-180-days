
from tools.calculator import (
    add,
    subtract,
    multiply,
    divide
)

from tools.registry import ToolRegistry
from agents.base_agent import BaseAgent

def create_agent():

    registry = ToolRegistry()

    # Register tools
    registry.register("add", add)
    registry.register("subtract", subtract)
    registry.register("multiply", multiply)
    registry.register("divide", divide)

    # Create agent
    agent = BaseAgent(
        name="Developer Agent",
        role="Mathematical assistant",
        tool_registry=registry
    )

    return agent

if __name__ == "__main__":

    agent = create_agent()

    print("Modular AI Agent Started")
    print("Available tools:", agent.tool_registry.list_tools())

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        try:

            result = agent.run(user_input)

            print("Agent:", result)

        except ValueError as error:

            print("Error:", error)