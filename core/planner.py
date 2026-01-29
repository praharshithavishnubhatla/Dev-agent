class Planner:
    def plan(self, user_intent: str) -> list:
        """
        Convert user intent into ordered steps
        """
        return [
            {"step": 1, "action": "analyze_intent", "input": user_intent},
            {"step": 2, "action": "execute_task", "input": user_intent},
        ]
