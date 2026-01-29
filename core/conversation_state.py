class ConversationState:
    def __init__(self):
        # 🔁 Intent lifecycle
        self.active_intent = None
        self.collected_args = {}
        self.pending_slots = []

        # 🧠 Last raw user input (needed for LLM & extraction)
        self.last_user_input = None

        # 🔐 Confirmation flow
        self.awaiting_confirmation = False
        self.confirmation_callback = None

        # 🔀 Disambiguation flow (file/path selection)
        self.awaiting_disambiguation = False
        self.candidate_paths = []

    def reset(self):
        self.active_intent = None
        self.collected_args = {}
        self.pending_slots = []

        self.last_user_input = None

        self.awaiting_confirmation = False
        self.confirmation_callback = None

        self.awaiting_disambiguation = False
        self.candidate_paths = []
