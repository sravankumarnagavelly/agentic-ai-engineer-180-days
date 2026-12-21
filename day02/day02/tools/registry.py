
class ToolRegistry:

    def __init__(self):
        self.tools = {}

    def register(self, name, function):

        if name in self.tools:
            raise ValueError(f"Tool already registered: {name}")

        self.tools[name] = function

    def execute(self, name, *args):

        if name not in self.tools:
            raise ValueError(f"Unknown tool: {name}")

        return self.tools[name](*args)

    def list_tools(self):

        return list(self.tools.keys())
