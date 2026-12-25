from utils import format_response
from memory import StonicMemorySystem
from voice import AdaptiveVoiceEngine
from search_engine import RealTimeSearchEngine
from task_manager import AutomatedTaskManager
from emotion_engine import EmotionallyAdaptiveEngine

class AIBroAssistant:
    def __init__(self, name="Stonic AI Bro Neural Core v3.0"):
        self.name = name
        self.memory_system = StonicMemorySystem()
        self.voice_engine = AdaptiveVoiceEngine()
        self.search_engine = RealTimeSearchEngine()
        self.task_manager = AutomatedTaskManager()
        self.emotion_engine = EmotionallyAdaptiveEngine()
        self.neural_synapse_load = "Stonic Optimal [99.99%]"

    def process_command(self, command):
        voice_profile = self.voice_engine.adapt_voice(command)
        cmd_lower = command.lower()
        if "hello" in cmd_lower:
            base_msg = f"[STONIC NEURAL LINK ESTABLISHED] Greetings, Stonic Operator. I am {self.name}. Adaptive Voice: {voice_profile['tone']}."
        elif "status" in cmd_lower:
            summary = self.memory_system.get_summary()
            tasks_count = len(self.task_manager.list_tasks())
            base_msg = f"[STONIC SYNAPSE STATUS] {self.name} online. Synapse load: {self.neural_synapse_load}. Memory entries: {summary['total_interactions']}. Active Tasks: {tasks_count}."
        elif "search" in cmd_lower:
            query = command.replace("search", "").strip() or "Stonic Ecosystem"
            search_res = self.search_engine.search(query)
            base_msg = f"[STONIC REAL-TIME SEARCH] Results for '{query}': {search_res['results'][0]['snippet']}"
        elif "task" in cmd_lower:
            task_title = command.replace("task", "").strip() or "Automated Stonic Optimization"
            new_task = self.task_manager.add_task(task_title)
            base_msg = f"[AUTOMATED TASK MANAGER] Created task #{new_task['id']}: '{new_task['title']}' [{new_task['priority']}]"
        else:
            base_msg = f"[STONIC QUANTUM PROCESSOR] Command executed with voice tone '{voice_profile['tone']}': '{command}'."

        response_msg = self.emotion_engine.adapt_response(command, base_msg)
        self.memory_system.record_interaction(command, response_msg)
        return format_response(response_msg)
