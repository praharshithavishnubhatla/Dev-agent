import os
import re

class ArgumentExtractor:
    def _clean_path(self, text):
        t = text.strip().strip("'\"")
        t = re.sub(r"^(explain|summarize|describe)\s+", "", t, flags=re.IGNORECASE).strip()
        return t
    
    COMMON_DIR_MISTAKES = {
        "downlaods": "downloads",
        "dowloads": "downloads",
        "deskotp": "desktop",
        "docments": "documents",
    }

    def _normalize_directory(self, value: str):
        COMMON_MISTAKES = {
            "downlaods": "downloads",
            "dowloads": "downloads",
            "deskotp": "desktop",
            "docments": "documents",
        }
        v = value.strip().lower()
        return COMMON_MISTAKES.get(v, v)

    def extract(self, intent, text):
        args = {}
        text_l = text.lower()

        # ---------- LLM SUMMARIZE ----------
        if intent == "llm_summarize_code":
            t = text.strip()
            tl = t.lower()

            # 1) Prefer quoted .py path anywhere
            q = re.search(r"""['"]([^'"]+?\.py)['"]""", t)
            if q:
                args["file_path"] = self._clean_path(q.group(1))
            else:
                # 2) Absolute path anywhere (unquoted)
                a = re.search(r"(/[^ \n\r\t]+?\.py)\b", t)
                if a:
                    args["file_path"] = self._clean_path(a.group(1))
                else:
                    # 3) Relative path token ending with .py
                    r = re.search(r"\b([A-Za-z0-9_.\-/]+\.py)\b", t)
                    if r:
                        args["file_path"] = self._clean_path(r.group(1))

            func_match = re.search(r"\bfunction\s+([a-zA-Z_][a-zA-Z0-9_]*)\b", t)
            if func_match:
                args["function_name"] = func_match.group(1)

            if "detailed" in tl:
                args["style"] = "detailed"
            elif "beginner" in tl:
                args["style"] = "beginner"
            else:
                args["style"] = "concise"

            return args

        # ---------- CREATE FILE ----------
        if intent == "create_file":
            match = re.search(r"\b([a-zA-Z0-9_\-]+\.[a-zA-Z0-9]+)\b", text)
            if match:
                args["filename"] = match.group(1)
            
            # Extract directory for file creation
            for word in text_l.split():
                norm = self._normalize_directory(word)
                if norm in {"desktop", "downloads", "documents"}:
                    args["directory"] = norm
                    break

        # ---------- CREATE FOLDER ----------
        if intent == "create_folder":
            # Extract directory for folder creation
            for word in text_l.split():
                norm = self._normalize_directory(word)
                if norm in {"desktop", "downloads", "documents"}:
                    args["directory"] = norm
                    break

        # ---------- OPEN FILE ----------
        if intent == "open_file":
            match = re.search(r"\b([a-zA-Z0-9_\-./~]+\.(py|txt|md|json|csv|yaml|yml))\b", text)
            if match:
                args["filename"] = self._clean_path(match.group(1))
        
        # ---------- OPEN FOLDER ----------
        if intent == "open_folder":
            m = re.search(r"open folder\s+(.+)$", text, re.IGNORECASE)
            if m:
                args["foldername"] = m.group(1).strip().strip("'\"")

        # ---------- DELETE ----------
        if intent == "delete_path":
            match = re.search(
                r"(?:delete|remove)\s+(?:file|folder)?\s*([\w\-\.]+)",
                text,
                re.IGNORECASE
            )
            if match:
                args["name"] = match.group(1)

        # ---------- RENAME ----------
        if intent == "rename_file":
            match = re.search(
                r"rename\s+([\w\-\.]+)\s+to\s+([\w\-\.]+)",
                text,
                re.IGNORECASE
            )
            if match:
                args["old_name"] = match.group(1)
                args["new_name"] = match.group(2)

            if "desktop" in text_l:
                args["old_directory"] = "desktop"
                args["new_directory"] = "desktop"

        # ---------- DEAD CODE (FILE) ----------
        if intent == "dead_code_in_file":
            match = re.search(r"([a-zA-Z0-9_\-./~]+\.py)", text)
            if match:
                args["file_path"] = self._clean_path(match.group(1))
        
        # ---------- DEAD CODE (DETECTOR) - ADD DIRECTORY SUPPORT ----------
        if intent == "dead_code_detector":
            if " in " in text_l:
                dir_pattern = r"in\s+(.+?)(?:\s|$)"
                match = re.search(dir_pattern, text_l)
                if match:
                    args["root"] = match.group(1).strip()

        # ---------- CODE INTENT SEARCH ----------
        if intent == "code_intent_search":
            cleaned = re.sub(
                r"(search|find|locate|code|files?)",
                "",
                text,
                flags=re.IGNORECASE
            )
            args["intent"] = cleaned.strip()
            
            # Add directory support
            if " in " in text_l:
                dir_pattern = r"in\s+(.+?)(?:\s|$)"
                match = re.search(dir_pattern, text_l)
                if match:
                    args["root"] = match.group(1).strip()

        # ---------- SEARCH OPERATIONS - Extract directory ----------
        if intent in ["search_files_by_name", "search_files_by_extension", 
                      "search_files_by_content", "list_recent_files"]:
            if " on " in text_l or " in " in text_l:
                dir_pattern = r"(?:on|in)\s+(.+?)(?:\s+file|$)"
                match = re.search(dir_pattern, text_l)
                if match:
                    args["root"] = match.group(1).strip()

        # ---------- SEARCH: NAME ----------
        if intent == "search_files_by_name":
            # Extract keyword - improved pattern
            # Try multiple patterns in order of specificity
            
            # Pattern 1: "named X" or "called X"
            match = re.search(
                r"(?:named|called)\s+([a-zA-Z0-9_\-]+)",
                text,
                re.IGNORECASE
            )
            
            if not match:
                # Pattern 2: "find/search/locate X" (excluding common words)
                match = re.search(
                    r"(?:find|search|locate)\s+(?:files?\s+)?([a-zA-Z0-9_\-]+)",
                    text,
                    re.IGNORECASE
                )
                if match:
                    keyword = match.group(1)
                    # Exclude common words that aren't actually search terms
                    if keyword.lower() not in {"files", "file", "named", "called", "on", "in"}:
                        args["keyword"] = keyword
            else:
                args["keyword"] = match.group(1)

        # ---------- SEARCH: EXTENSION ----------
        if intent == "search_files_by_extension":
            match = re.search(r"(\.\w+)", text)
            if match:
                args["extension"] = match.group(1)

        # ---------- SEARCH: CONTENT ----------
        if intent == "search_files_by_content":
            match = re.search(
                r"(?:for|containing|inside|with)\s+([a-zA-Z0-9_\-]+)",
                text,
                re.IGNORECASE
            )
            if match:
                args["keyword"] = match.group(1).strip()

        # ---------- RECENT FILES ----------
        if intent == "list_recent_files":
            match = re.search(r"(\d+)", text)
            if match:
                args["limit"] = int(match.group(1))

        # ---------- INSTALL PACKAGES ----------
        if intent == "install_packages":
            match = re.search(
                r"install\s+(.+?)(?:\s+in\s+|\s+into\s+|$)",
                text,
                re.IGNORECASE
            )

            if match:
                pkg_text = match.group(1).strip()
                if pkg_text.lower() not in {"package", "packages"}:
                    packages = [p.strip() for p in pkg_text.replace(",", " ").split() if p.strip()]
                    packages = [p for p in packages if p.lower() not in {"package", "packages"}]
                    if packages:
                        args["packages"] = packages

            path_match = re.search(
                r"(?:in|into)\s+(.+)$",
                text,
                re.IGNORECASE
            )
            if path_match:
                args["project_path"] = path_match.group(1).strip().strip("'\"")

        # ---------- VIRTUAL ENV ----------
        if intent == "create_virtualenv":
            match = re.search(r"in\s+['\"]?(.+?)['\"]?$", text, re.IGNORECASE)
            if match:
                args["project_path"] = match.group(1).strip()

        # ---------- GIT ----------
        if intent in ["git_status", "git_last_commits"]:
            match = re.search(r"\bin\s+([a-zA-Z0-9_\- ]+)$", text, re.IGNORECASE)
            if match:
                args["project_name"] = match.group(1).strip()

            if intent == "git_last_commits":
                num = re.search(r"\b(\d+)\b", text)
                if num:
                    args["limit"] = int(num.group(1))
        
        # ---------- WEB SEARCH ----------
        if intent == "open_web_search":
            cleaned = re.sub(
                r"(search web|google|search internet|look up|for)",
                "",
                text,
                flags=re.IGNORECASE
            )
            args["query"] = cleaned.strip()

        # ---------- FETCH URL ----------
        if intent == "fetch_url":
            match = re.search(r"(https?://[^\s]+)", text)
            if match:
                args["url"] = match.group(1)

        return args