import json
import os

class StonicMemorySystem:
    def __init__(self, storage_path="stonic_memory.json"):
        self.storage_path = storage_path
        self.memory = {
            "user_preferences": {"preferred_tone": "Stonic Elite", "voice_modulations": "adaptive"},
            "interaction_history": [],
            "custom_entities": {}
        }
        self.load_memory()

    def load_memory(self):
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, "r") as f:
                    self.memory = json.load(f)
            except Exception:
                pass

    def save_memory(self):
        try:
            with open(self.storage_path, "w") as f:
                json.dump(self.memory, f, indent=2)
        except Exception:
            pass

    def record_interaction(self, command, response):
        self.memory["interaction_history"].append({"command": command, "response": response})
        self.save_memory()

    def get_summary(self):
        return {
            "total_interactions": len(self.memory["interaction_history"]),
            "preferences": self.memory["user_preferences"]
        }
