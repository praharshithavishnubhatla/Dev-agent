class ToolReasoner:
    def __init__(self, registry):
        self.registry = registry

    def select_tool(self, intent: str):
        """
        Very simple heuristic-based tool selector.
        Can be replaced with LLM later.
        """
        intent = intent.lower()

        if "dead code" in intent:
            return "dead_code_detector"
        if "search" in intent:
            return "search_files_by_content"
        if "run" in intent:
            return "run_project"
        if "file" in intent:
            return "open_file"
        if "git" in intent:
            return "git_status"

        return None

    def execute(self, tool_name, **kwargs):
        if tool_name not in self.registry:
            raise ValueError(f"Tool {tool_name} not found")

        return self.registry[tool_name](**kwargs)
