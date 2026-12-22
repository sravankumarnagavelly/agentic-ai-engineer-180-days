from agents.claude_agent import ClaudeAgent

def create_agent():
    name = "Gen ai"
    systemprompt = "help with mathematics"
    agent1 = ClaudeAgent(name = name, systemprompt = systemprompt)
    return agent1

if __name__ == "__main__":
    agent = create_agent()

    print("hello")
    print("YOU: ")
    while True:
        inputtext = input()
        resp = agent.chat(inputtext)
        print(resp)

    


