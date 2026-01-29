class Observer:
    def verify(self, result):
        if result is None:
            return False, "Execution returned no output"
        return True, "Success"
