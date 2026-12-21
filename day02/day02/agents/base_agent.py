
import re

class BaseAgent:

    def __init__(self, name, role, tool_registry):

        self.name = name
        self.role = role
        self.tool_registry = tool_registry

        self.execution_history = []

    def plan(self, user_input):

        text = user_input.lower()

        numbers = re.findall(
            r"-?\d+(?:\.\d+)?",
            text
        )

        if len(numbers) < 2:
            raise ValueError("Please provide two numbers")

        a, b = map(float, numbers[:2])

        if any(x in text for x in ["add", "plus", "sum"]):
            tool = "add"

        elif any(x in text for x in ["subtract", "minus"]):
            tool = "subtract"

        elif any(x in text for x in ["multiply", "times"]):
            tool = "multiply"

        elif any(x in text for x in ["divide", "divided"]):
            tool = "divide"

        else:
            raise ValueError("Operation not supported")

        return {
            "tool": tool,
            "arguments": [a, b]
        }

    def execute(self, action):

        result = self.tool_registry.execute(
            action["tool"],
            *action["arguments"]
        )

        self.execution_history.append({
            "action": action,
            "result": result
        })

        return result

    def run(self, user_input):

        print(f"\n[{self.name}] Processing request")

        action = self.plan(user_input)

        print("[AGENT] Selected tool:", action["tool"])

        result = self.execute(action)

        print("[AGENT] Result:", result)

        return result