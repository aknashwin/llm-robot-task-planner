# LLM Robot Task Planner

A natural language interface for industrial robot task planning powered by Claude AI. Converts plain English instructions into detailed, structured robot action sequences with preconditions, safety checks, and expected outcomes.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Claude AI](https://img.shields.io/badge/Claude-AI-orange?style=flat)
![Anthropic](https://img.shields.io/badge/Anthropic-API-blue?style=flat)
![Robotics](https://img.shields.io/badge/Robotics-Task%20Planning-green?style=flat)

## 📋 Overview

This project demonstrates how Large Language Models can be applied to robotics task planning — one of the most active research areas in modern robotics. Given a natural language instruction, the system:

- Selects the most appropriate robot type for the task
- Estimates task complexity and completion time
- Generates a detailed step-by-step action sequence with parameters
- Identifies preconditions that must be met before execution
- Produces safety checks aligned with industrial robotics standards
- Defines a clear expected outcome for validation

This bridges the gap between human intent and robot execution — a core challenge in intelligent automation systems.

## 🤖 Example Output

**Input:** *"Pick up the red box from conveyor A and place it on shelf B"*

```
╔══════════════════════════════════════════════════════╗
║              LLM ROBOT TASK PLANNER                  ║
╚══════════════════════════════════════════════════════╝

  Task        : Pick up the red box from conveyor A and place it on shelf B
  Robot       : 6-axis industrial robotic arm with gripper
  Complexity  : LOW
  Est. Time   : 15-20 seconds

──────────────────────────────────────────────────────
  PRECONDITIONS
──────────────────────────────────────────────────────
  ✓ Red box is present and stationary on conveyor A
  ✓ Conveyor A is stopped or synchronized with robot
  ✓ Shelf B has available space for placement
  ✓ Gripper is in open position and functional
  ✓ Path between conveyor A and shelf B is clear

──────────────────────────────────────────────────────
  ACTION SEQUENCE
──────────────────────────────────────────────────────
  [1] MOVE_TO_CONVEYOR
      Description : Move robot arm to position above conveyor A pickup zone
      Parameters  : speed: 80%, position: conveyor_A_pickup_coords
      Duration    : 3 seconds
  [2] DETECT_OBJECT
      Description : Use vision system to locate and confirm red box position
      Parameters  : target: red_box, color_filter: red, tolerance: ±5mm
      Duration    : 1 second
  ...

──────────────────────────────────────────────────────
  SAFETY CHECKS
──────────────────────────────────────────────────────
  ⚠ Verify gripper has secured object before lifting
  ⚠ Monitor collision detection throughout movement path
  ⚠ Ensure no personnel in robot work envelope during operation
```

## 🛠️ Tech Stack

- **Python** — Core language
- **Anthropic Claude API** — LLM for task plan generation
- **Custom prompt engineering** — Structured JSON output from natural language

## 📁 Project Structure

```
llm-robot-task-planner/
│
├── main.py               # Entry point — run demo or custom instruction
├── planner.py            # RobotTaskPlanner class using Claude API
├── utils.py              # Task plan formatting and display
└── requirements.txt      # Project dependencies
```

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/aknashwin/llm-robot-task-planner.git
cd llm-robot-task-planner
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set your Anthropic API key
```bash
# Windows
$env:ANTHROPIC_API_KEY="sk-ant-your-key-here"

# Mac/Linux
export ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

### 5. Run the demo
```bash
python main.py
```

### 6. Run with a custom instruction
```bash
python main.py --instruction "Weld the joint between component A and component B"
```

## 💡 Demo Instructions

The default demo runs three example instructions:

- *"Pick up the red box from conveyor A and place it on shelf B"*
- *"Inspect the weld seam on component 7 for defects"*
- *"Sort incoming packages by size into three separate bins"*

## ⚙️ Arguments

| Argument | Description |
|---|---|
| `--instruction` | Custom natural language robot instruction |
| `--api-key` | Anthropic API key (or set via environment variable) |

## 🔬 How It Works

1. User provides a natural language instruction
2. The instruction is sent to Claude with a structured system prompt
3. Claude returns a JSON task plan with actions, parameters and safety checks
4. The plan is parsed, validated and formatted for terminal display

The system prompt enforces a strict JSON schema ensuring consistent, machine-readable output regardless of the instruction complexity.

## 🔮 Future Improvements

- ROS2 integration to execute generated plans on real or simulated robots
- Gazebo simulation environment for plan validation before deployment
- Web interface for interactive task planning and plan editing
- Support for multi-robot coordination and parallel task execution
- Feedback loop — robot execution results fed back to refine future plans
