import anthropic
import json
import re

SYSTEM_PROMPT = """You are an expert robot task planner. When given a natural language instruction, 
you break it down into a structured sequence of robot actions.

You must respond with ONLY valid JSON in this exact format, no other text:
{
    "task": "brief task description",
    "robot_type": "type of robot best suited",
    "complexity": "LOW/MEDIUM/HIGH",
    "estimated_time": "estimated completion time",
    "preconditions": [
        "condition 1",
        "condition 2"
    ],
    "actions": [
        {
            "action": "action name",
            "description": "what the robot does",
            "parameters": "speed, force, coordinates etc",
            "duration": "estimated duration"
        }
    ],
    "safety_checks": [
        "safety check 1",
        "safety check 2"
    ],
    "expected_outcome": "what should happen when complete"
}"""

class RobotTaskPlanner:
    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = "claude-opus-4-5"

    def plan(self, instruction: str) -> dict:
        """
        Convert a natural language instruction into a structured robot task plan.
        """
        print(f"\nProcessing instruction: '{instruction}'")
        print("Generating task plan...\n")

        message = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": f"Create a robot task plan for: {instruction}"
                }
            ],
            system=SYSTEM_PROMPT
        )

        response_text = message.content[0].text

        # Clean response and parse JSON
        clean = re.sub(r"```json|```", "", response_text).strip()
        plan = json.loads(clean)
        plan["task"] = instruction
        return plan