def format_task_plan(plan: dict) -> str:
    """Format a robot task plan for terminal display."""
    output = f"""
╔══════════════════════════════════════════════════════╗
║              LLM ROBOT TASK PLANNER                  ║
╚══════════════════════════════════════════════════════╝

  Task        : {plan.get('task', 'N/A')}
  Robot       : {plan.get('robot_type', 'Generic Robot Arm')}
  Complexity  : {plan.get('complexity', 'N/A')}
  Est. Time   : {plan.get('estimated_time', 'N/A')}

──────────────────────────────────────────────────────
  PRECONDITIONS
──────────────────────────────────────────────────────"""

    for condition in plan.get('preconditions', []):
        output += f"\n  ✓ {condition}"

    output += f"""

──────────────────────────────────────────────────────
  ACTION SEQUENCE
──────────────────────────────────────────────────────"""

    for i, action in enumerate(plan.get('actions', []), 1):
        output += f"""
  [{i}] {action.get('action', '').upper()}
      Description : {action.get('description', '')}
      Parameters  : {action.get('parameters', '')}
      Duration    : {action.get('duration', '')}"""

    output += f"""

──────────────────────────────────────────────────────
  SAFETY CHECKS
──────────────────────────────────────────────────────"""

    for check in plan.get('safety_checks', []):
        output += f"\n  ⚠ {check}"

    output += f"""

──────────────────────────────────────────────────────
  EXPECTED OUTCOME
──────────────────────────────────────────────────────
  {plan.get('expected_outcome', 'N/A')}

╚══════════════════════════════════════════════════════╝
"""
    return output