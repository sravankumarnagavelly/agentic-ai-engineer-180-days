
import re

# --------------------------------
# 1. Define available tools
# --------------------------------

def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b

def multiply_numbers(a, b):
    return a * b

# --------------------------------
# 2. Tool registry
# --------------------------------

TOOLS = {
    "add": add_numbers,
    "subtract": subtract_numbers,
    "multiply": multiply_numbers
}

# --------------------------------
# 3. Simple planner
# --------------------------------

def planner(user_input):

    text = user_input.lower()

    numbers = re.findall(r"-?\d+(?:\.\d+)?", text)

    if len(numbers) < 2:
        return None

    a, b = map(float, numbers[:2])

    if any(word in text for word in ["add", "plus", "sum"]):
        return {
            "tool": "add",
            "arguments": [a, b]
        }

    elif any(word in text for word in ["subtract", "minus"]):
        return {
            "tool": "subtract",
            "arguments": [a, b]
        }

    elif any(word in text for word in ["multiply", "times"]):
        return {
            "tool": "multiply",
            "arguments": [a, b]
        }

    return None

# --------------------------------
# 4. Agent execution loop
# --------------------------------

def run_agent(user_input):

    print("\n[AGENT] Understanding request...")

    action = planner(user_input)

    if action is None:
        return "I could not identify a supported operation."

    print("[AGENT] Planning completed.")
    print("[AGENT] Selected tool:", action["tool"])

    tool = TOOLS.get(action["tool"])

    if tool is None:
        return "Tool not available."

    print("[AGENT] Executing tool...")

    result = tool(*action["arguments"])

    print("[AGENT] Observation:", result)

    return f"Final answer: {result}"

# --------------------------------
# 5. Main application
# --------------------------------

if __name__ == "__main__":

    print("Welcome to Day 1 AI Agent")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        response = run_agent(user_input)

        print("\nAgent:", response)