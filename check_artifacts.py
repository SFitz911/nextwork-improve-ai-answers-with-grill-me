"""Checks the saved artifacts from the grilling sessions."""
import pathlib, re
ctx = pathlib.Path("artifacts/CONTEXT.md").read_text()
plan = pathlib.Path("artifacts/IMPLEMENTATION-PLAN.md").read_text()
terms = re.findall(r"^\*\*(.+?)\*\*:", ctx, re.M)
assert len(terms) >= 5, terms
print("CONTEXT.md terms:", ", ".join(terms))
used = [t for t in terms if t in plan]
assert len(used) >= 4, used
print(f"fresh-agent plan reuses {len(used)}/{len(terms)} glossary terms: {', '.join(used)}")
steps = re.findall(r"^\d+\. ", plan, re.M); assert len(steps) >= 5; print(f"plan has {len(steps)} numbered steps")
t = pathlib.Path("docs/claude-code-session.md").read_text()
for need in ["/grill-me", "/grill-with-docs", "Secret mission", '"skill": "grilling"']:
    assert need in t, need
print("OK transcripts cover /grill-me, /grill-with-docs, the grilling skill call, and the fresh-agent handoff")
