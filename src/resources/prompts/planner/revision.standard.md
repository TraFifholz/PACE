Write JSON to `{{patch_ref}}` with an edits list. Use
{"heading":"## Exact unique heading","new":"## Exact unique heading\n\nUpdated text"}
for a section, or {"old":"unique exact passage","new":"replacement"} for an
inline edit. The Host applies the edits to the bound route `{{base_ref}}`.

Update the affected dependencies and their downstream uses in place. If an
older route contains a next-task section, use it to identify the available
open obligations and their prerequisites for Director. Preserve live anchors
and all unaffected branches. If the evidence leaves the DAG unchanged, use
an empty edits list and set relations_unchanged=true. Request a route rewrite
when local edits cannot represent the new graph.
