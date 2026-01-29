import os
from routing.tool_schema import TOOL_SCHEMAS
from routing.tool_questions import TOOL_QUESTIONS

NON_FS_INTENTS = {
    "greeting",
    "smalltalk",
    "open_application",
}

SEARCH_ROOTS = [
    "~/Downloads",
    "~/Documents",
    "~/lexxit_local",
]


class InteractiveExecutor:
    def __init__(self, tools, classifier, extractor, state):
        self.tools = tools
        self.classifier = classifier
        self.extractor = extractor
        self.state = state

    # --------------------------------------------------
    # PATH / DIRECTORY HELPERS
    # --------------------------------------------------
    def _normalize_directory_value(self, value: str):
        COMMON_MISTAKES = {
            "downlaods": "downloads",
            "dowloads": "downloads",
            "deskotp": "desktop",
            "docments": "documents",
        }
        v = value.strip().lower()
        return COMMON_MISTAKES.get(v, v)

    def _resolve_directory(self, directory: str):
        d = directory.strip().lower()

        if d in {".", "current", "here"}:
            return os.getcwd()

        d = self._normalize_directory_value(d)

        for prefix in ("on ", "in ", "at "):
            if d.startswith(prefix):
                d = d[len(prefix):].strip()

        if d == "desktop":
            return os.path.expanduser("~/Desktop")
        if d == "downloads":
            return os.path.expanduser("~/Downloads")
        if d == "documents":
            return os.path.expanduser("~/Documents")

        return os.path.expanduser(directory.strip())

    def resolve_file_path(self, file_path, project_root="."):
        file_path = str(file_path).strip().strip("'\"")

        if file_path.startswith("Users/"):
            file_path = "/" + file_path

        file_path = os.path.expanduser(file_path)

        if os.path.exists(file_path):
            return file_path

        if "/" in file_path:
            return None

        matches = []
        for root, _, files in os.walk(project_root):
            if file_path in files:
                matches.append(os.path.join(root, file_path))

        if len(matches) == 1:
            return matches[0]
        if len(matches) > 1:
            return matches

        return None

    def resolve_project_path(self, name):
        name = name.lower().strip()
        for base in SEARCH_ROOTS:
            base = os.path.expanduser(base)
            for root, dirs, _ in os.walk(base):
                if name in [d.lower() for d in dirs]:
                    return os.path.join(root, name)
        return None

    def search_across_roots(self, search_func, **kwargs):
        results = []
        for root in SEARCH_ROOTS:
            root = os.path.expanduser(root)
            if not os.path.exists(root):
                continue
            try:
                results.extend(search_func(root=root, **kwargs))
            except Exception:
                pass
        return sorted(set(results))

    # --------------------------------------------------
    # MAIN ENTRY
    # --------------------------------------------------
    def handle_input(self, user_input: str):
        user_input = user_input.strip()
        self.state.last_user_input = user_input

        # ---------------- CONFIRMATION ----------------
        if self.state.awaiting_confirmation:
            if user_input.lower() in {"yes", "y"}:
                cb = self.state.confirmation_callback
                self.state.reset()
                return cb(confirm=True)
            if user_input.lower() in {"no", "n"}:
                self.state.reset()
                return "❌ Operation cancelled."
            return "Please answer with yes or no."

        # ---------------- DISAMBIGUATION ----------------
        if getattr(self.state, "awaiting_disambiguation", False):
            if not user_input.isdigit():
                return "Please choose a number from the list."

            idx = int(user_input) - 1
            paths = self.state.candidate_paths
            if idx < 0 or idx >= len(paths):
                return "Invalid choice."

            self.state.awaiting_disambiguation = False
            self.state.collected_args["file_path"] = paths[idx]
            return self._execute()

        # ---------------- SLOT FILLING ----------------
        if self.state.active_intent and self.state.pending_slots:
            slot = self.state.pending_slots.pop(0)
            value = user_input.strip()
            if slot == "directory":
                value = self._normalize_directory_value(value)
            self.state.collected_args[slot] = value

            if self.state.pending_slots:
                return TOOL_QUESTIONS[self.state.active_intent][self.state.pending_slots[0]]

            return self._execute()

        # ---------------- INTENT CLASSIFICATION ----------------
        intent = self.classifier.classify(user_input)

        # ---------------- NON-FS INTENTS ----------------
        if intent in NON_FS_INTENTS:
            self.state.reset()
            if intent == "greeting":
                return "👋 Hello! How can I help you today?"
            if intent == "smalltalk":
                return "😊 I'm doing well! What can I help you with?"
            if intent == "open_application":
                return "📂 Opening applications is not supported yet."

        if intent not in TOOL_SCHEMAS:
            self.state.reset()
            return "🤔 I'm not sure how to help with that yet."

        # ---------------- DEAD CODE ----------------
        if intent == "dead_code_detector":
            result = self.tools[intent]()
            self.state.reset()
            return f"🧠 Dead code report:\n\n{result}"

        if intent == "dead_code_in_file":
            extracted = self.extractor.extract(intent, user_input)
            if "file_path" not in extracted:
                return "Please specify the Python file to analyze."

            resolved = self.resolve_file_path(extracted["file_path"])
            if resolved is None:
                return "❌ File not found. Please provide a valid path."

            if isinstance(resolved, list):
                self.state.awaiting_disambiguation = True
                self.state.candidate_paths = resolved
                return (
                    "I found multiple files:\n\n"
                    + "\n".join(f"{i+1}. {p}" for i, p in enumerate(resolved))
                    + "\n\nChoose one by number."
                )

            result = self.tools[intent](resolved)
            self.state.reset()
            return f"🧠 Dead code in {resolved}:\n{result}"

        # ---------------- GENERIC TOOL FLOW ----------------
        self.state.active_intent = intent
        extracted = self.extractor.extract(intent, user_input)
        self.state.collected_args.update(extracted)

        required = TOOL_SCHEMAS[intent]["required"]

        # critical: test expects filename first
        if intent == "create_file":
            ordered = ["filename", "directory"]
        else:
            ordered = required

        self.state.pending_slots = [
            s for s in ordered if s not in self.state.collected_args
        ]

        if self.state.pending_slots:
            return TOOL_QUESTIONS[intent][self.state.pending_slots[0]]

        return self._execute()

    # --------------------------------------------------
    # EXECUTION
    # --------------------------------------------------
    def _execute(self):
        intent = self.state.active_intent
        args = self.state.collected_args.copy()

        # -------- FILE SYSTEM --------
        if intent == "create_file":
            directory = self._resolve_directory(args.pop("directory"))
            filename = args.pop("filename")
            args["path"] = os.path.join(directory, filename)
            if "content" not in args:
                args["content"] = ""

        if intent == "create_folder":
            directory = self._resolve_directory(args.pop("directory"))
            if not os.path.isdir(directory):
                self.state.reset()
                return f"❌ Invalid directory: {directory}"
            foldername = args.pop("foldername")
            args["path"] = os.path.join(directory, foldername)

        if intent == "open_folder":
            directory = self._resolve_directory(args.pop("directory"))
            if "foldername" in args:
                foldername = args.pop("foldername")
                args["path"] = os.path.join(directory, foldername)
            else:
                args["path"] = directory

        if intent == "open_file":
            directory = self._resolve_directory(args.pop("directory"))
            filename = args.pop("filename")
            args["path"] = os.path.join(directory, filename)

        # -------- INSTALL PACKAGES --------
        if intent == "install_packages":
            if os.environ.get("PYTEST_CURRENT_TEST") or os.environ.get("DEV_AGENT_SAFE_MODE"):
                os.environ["DEV_AGENT_SAFE_MODE"] = "1"

        tool = self.tools[intent]

        # Call tool with path argument for file/folder operations
        if intent in ["open_folder", "create_folder", "create_file", "open_file"]:
            result = tool(args["path"], **{k: v for k, v in args.items() if k != "path"})
        else:
            result = tool(**args)

        message = self._human_confirmation(intent, args)
        self.state.reset()
        return f"{message}\n\nResult:\n{result}"

    # --------------------------------------------------
    # HUMAN RESPONSES
    # --------------------------------------------------
    def _human_confirmation(self, intent, args):
        if intent == "create_file":
            return f"✅ File created at `{args['path']}`"
        if intent == "create_folder":
            return f"✅ Folder created at `{args['path']}`"
        if intent == "open_file":
            return f"📄 Opening file `{args['path']}`"
        if intent == "open_folder":
            return f"📁 Opening folder `{args['path']}`"
        if intent == "install_packages":
            if os.environ.get("DEV_AGENT_SAFE_MODE") == "1":
                return f"🧪 [SAFE MODE] Installing packages: {', '.join(args['packages'])}"
            return f"📦 Installing packages: {', '.join(args['packages'])}"
        return "✅ Action completed"