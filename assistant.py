from utils import format_response

class AIBroAssistant:
    def __init__(self, name="AI Bro"):
        self.name = name
        self.memory = []

    def process_command(self, command):
        self.memory.append(command)
        if "hello" in command.lower():
            return format_response(f"Hello! I am {self.name}, your virtual assistant.")
        elif "status" in command.lower():
            return format_response(f"{self.name} is fully operational and ready.")
        else:
            return format_response(f"Processed command: {command}")
