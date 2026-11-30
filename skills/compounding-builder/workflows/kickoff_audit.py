"""Antigravity Dynamic Workflow. See references/antigravity.md."""

import json
from pathlib import Path

idea = args.get("idea")
if not isinstance(idea, str) or not idea.strip():
    raise ValueError("idea is required")
skill = Path(args["skill_dir"])
if not skill.is_absolute() or not WORKSPACES or Path.cwd() != Path(WORKSPACES[0]).resolve():
    raise ValueError("use an absolute skill_dir and the primary workspace as Cwd")

phase("Examine the product bet")
context = json.dumps({"idea": idea, "constraints": args.get("constraints", "")})
questions = [
    ("Durability", "What is easily copied? Identify one concrete asset or feedback loop "
     "whose value grows with use, and evidence that would disprove the bet."),
    ("Ambition", "What bigger outcome matters to this user? Propose two or three distinct "
     "prototype angles with an observable craft standard and explicit non-goals."),
    ("Verification", "Read the workspace and its configured checks. Identify the smallest "
     "end-to-end proof, real commands, invariants, and meaningful stop criteria. "
     "Label missing checks and unverified assumptions."),
]
reports = await parallel(questions, lambda item: agent(
    item[1] + "\nProject brief:\n" + context,
    schema={"type": "string"}, role=item[0], type_name="research",
))

phase("Draft the charter")
template = (skill / "templates/project-charter.md").read_text(encoding="utf-8")
charter = await agent(
    "Draft a one-page charter using the template. Preserve disagreements and owner decisions. "
    "Mark proposed commands and unverified facts explicitly. Return the draft as text.\n"
    + context + "\n" + template + "\nReports:\n" + json.dumps(reports),
    schema={"type": "string"}, role="Charter editor", type_name="research",
)
if not charter.strip():
    raise ValueError("the charter editor returned an empty draft")
print(json.dumps({"status": "DRAFT", "charter_markdown": charter}))
