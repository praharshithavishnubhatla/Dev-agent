import re

import re

class IntentClassifier:
    def __init__(self):
        self.stop_words = {
            "a", "an", "the", "please", "to", "on", "in", "with", "for"
        }

        # ✅ Execution intent keywords (USED, not dead config)
        self.EXECUTION_KEYWORDS = {
            "install_packages": [
                "install package",
                "install packages",
                "pip install",
                "install dependency",
                "add dependency"
            ]
        }


    def _normalize(self, text: str) -> str:
        text = text.lower()
        words = text.split()
        # Don't filter stop words for create intents to preserve "on desktop"
        words = [w for w in words if w not in self.stop_words]
        return " ".join(words)

    def classify(self, text: str) -> str:
        text = re.sub(r"^[^a-zA-Z]+", "", text)
        text_l = text.lower()
        
        # --------------------------------------------------
        # CHECK FILE SYSTEM PATTERNS BEFORE NORMALIZATION
        # --------------------------------------------------
        # This prevents "create file on desktop" from becoming "create file desktop"
        # Also handle "create test.py" (file with extension implies file creation)
        if re.search(r"\bcreate\b.*\bfile\b", text_l) or \
           (re.search(r"\bcreate\b", text_l) and re.search(r"\w+\.\w+", text_l)):
            return "create_file"

        if re.search(r"\bcreate\b.*\bfolder\b", text_l):
            return "create_folder"
        
        # Now normalize for other checks
        normalized = self._normalize(text)
        # If user reply is just a .py path (common after follow-up question)
        # If user reply is ONLY a .py path (used after follow-up question)
        if re.fullmatch(r"\s*['\"]?(/[^'\"]+\.py|[A-Za-z0-9_.\-/]+\.py)['\"]?\s*", text, flags=re.IGNORECASE):
            return "llm_summarize_code"



        if "virtual env" in text_l or "virtualenv" in text_l or "venv" in text_l:
            return "create_virtualenv"
        # ------------------------------------
        # EXECUTION INTENTS (KEYWORD-DRIVEN)
        # ------------------------------------
        for intent, phrases in self.EXECUTION_KEYWORDS.items():
            if any(p in text_l for p in phrases):
                return intent

        # --------------------------------------------------
        # LLM CODE EXPLANATION (TOP PRIORITY)
        # --------------------------------------------------
        # If user reply is ONLY a .py path (used after follow-up question)
        if re.fullmatch(r"\s*['\"]?(/[^'\"]+\.py|[A-Za-z0-9_.\-/]+\.py)['\"]?\s*", text, flags=re.IGNORECASE):
            return "llm_summarize_code"


        if text_l.startswith(("explain", "summarize", "describe")):
            if ".py" in text_l:
                return "llm_summarize_code"

        # --------------------------------------------------
        # DEAD CODE ANALYSIS (MUST COME EARLY)
        # --------------------------------------------------
        # DEAD CODE ANALYSIS (MUST COME EARLY)
        if "dead code" in text_l:
            if ".py" in text_l:
                return "dead_code_in_file"
            return "dead_code_detector"

        # LLM CODE EXPLANATION
        if text_l.startswith(("explain", "summarize", "describe")):
            if ".py" in text_l:
                return "llm_summarize_code"


        # --------------------------------------------------
        # CODE SEARCH
        # --------------------------------------------------
        if text_l.startswith(("find", "search", "locate")) and "code" in text_l:
            return "code_intent_search"

        # --------------------------------------------------
        # GREETINGS / SMALLTALK
        # --------------------------------------------------
        if normalized in {"hi", "hello", "hey"}:
            return "greeting"
        
        # -------- WEB SEARCH --------
        if text_l.startswith(("search web", "google", "search internet", "look up")):
            return "open_web_search"

        if "http://" in text_l or "https://" in text_l:
            return "fetch_url"

        if text_l.startswith(("open website", "open url", "fetch url")):
            return "fetch_url"

        # --------------------------------------------------
        # EXECUTION TOOLS
        # --------------------------------------------------
        if (
            "pip install" in text_l
            or re.search(r"\binstall\b", text_l)
            or "add dependency" in text_l
            or "install package" in text_l
        ):
            return "install_packages"

        

        # -------- EXTENSION SEARCH (explicit) --------
        if re.search(r"\.\w+\s+files?", text_l):
            return "search_files_by_extension"
        # ------------------------------
        # SEARCH (MUST COME BEFORE OPEN)
        # ------------------------------
        if text_l.startswith(("find", "search", "locate")):
            if "containing" in text_l or "inside" in text_l or "with" in text_l:
                return "search_files_by_content"
            if any(k in text_l for k in ("content", "for")):
                return "search_files_by_content"
            if "extension" in text_l or text_l.strip().startswith("."):
                return "search_files_by_extension"
            return "search_files_by_name"
        
        # --------------------------------------------------
        # FILE SYSTEM TOOLS
        # --------------------------------------------------
        if normalized.startswith("preview"):
            return "preview_file"
        
        if normalized.startswith("open folder") or "open folder" in text_l:
            return "open_folder"

        if normalized.startswith("open"):
            return "open_file"

        if re.search(r"\brename\b", normalized):
            return "rename_file"

        if re.search(r"\bdelete\b|\bremove\b", normalized):
            return "delete_path"

        # -------- GIT INTENTS --------
        if "git status" in text_l:
            return "git_status"

        if any(word in text_l for word in ["commits", "commit history", "recent commits"]):
            if "git" in text_l or "last" in text_l or "recent" in text_l:
                return "git_last_commits"

        # -------- RECENT FILES --------
        if any(kw in text_l for kw in [
            "recent files",
            "latest files",
            "modified files",
            "last files"
        ]):
            return "list_recent_files"
        # --------------------------------------------------
        # SEARCH FALLBACK
        # --------------------------------------------------
        if "search" in normalized:
            return "search_files_by_content"

        return "unknown"