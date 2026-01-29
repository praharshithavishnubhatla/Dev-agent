from routing.tool_registry import TOOL_REGISTRY
from routing.intent_classifier import IntentClassifier
from routing.argument_extractor import ArgumentExtractor
from core.conversation_state import ConversationState
from core.interactive_executor import InteractiveExecutor

def run_agent():
    state = ConversationState()
    executor = InteractiveExecutor(
        tools=TOOL_REGISTRY,
        classifier=IntentClassifier(),
        extractor=ArgumentExtractor(),
        state=state
    )

    print("🤖 Interactive Agent Ready (type 'exit' to quit)")

    while True:
        user_input = input("\n🧠 You: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        response = executor.handle_input(user_input)
        print("🤖 Agent:", response)

if __name__ == "__main__":
    run_agent()
