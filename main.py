import os
import argparse
from planner import RobotTaskPlanner
from utils import format_task_plan

def main():
    parser = argparse.ArgumentParser(
        description="LLM-Powered Robot Task Planner"
    )
    parser.add_argument("--instruction", type=str,
                        help="Natural language robot instruction")
    parser.add_argument("--api-key", type=str,
                        default=os.environ.get("ANTHROPIC_API_KEY"),
                        help="Anthropic API key")
    args = parser.parse_args()

    if not args.api_key:
        print("Error: No API key provided.")
        print("Set ANTHROPIC_API_KEY environment variable or use --api-key flag.")
        return

    if not args.instruction:
        # Run demo examples if no instruction provided
        demo_instructions = [
            "Pick up the red box from conveyor A and place it on shelf B",
            "Inspect the weld seam on component 7 for defects",
            "Sort incoming packages by size into three separate bins"
        ]

        planner = RobotTaskPlanner(api_key=args.api_key)

        for instruction in demo_instructions:
            plan = planner.plan(instruction)
            print(format_task_plan(plan))
            print("\n" + "="*60 + "\n")
    else:
        planner = RobotTaskPlanner(api_key=args.api_key)
        plan = planner.plan(args.instruction)
        print(format_task_plan(plan))

if __name__ == "__main__":
    main()