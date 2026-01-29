from routing.tool_schema import TOOL_SCHEMAS

class MissingArgumentHandler:
    def resolve(self, tool_name, args):
        schema = TOOL_SCHEMAS[tool_name]
        missing = []

        for req in schema["required"]:
            if req not in args or args[req] in (None, "", [], {}):
                missing.append(req)

        return missing
