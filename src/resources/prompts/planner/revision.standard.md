Write JSON to `{{patch_ref}}` with an edits list. Use
{"heading":"## Exact unique heading","new":"## Exact unique heading\n\nUpdated text"}
for a section, or {"old":"unique exact passage","new":"replacement"} for an
inline edit. Each edit selects one passage by heading or by old text. The
Host applies the edits in order to the bound route `{{base_ref}}`.

For a changed section use its unique heading and replacement, so the earlier
section stays in the base file. Reserve old/new for a short unique inline
passage. Record changed edges in route_relations.json. Change the prose where
the new evidence changes a mathematical inference or the next choice. If an
older route contains a next-task section, use it to identify the available
open obligations and their prerequisites for Director. Preserve live anchors
and all unaffected branches. Use an empty edits list when the text is unchanged.
When only the text changes or both text and DAG are unchanged, the JSON Boolean
relations_unchanged=true lets the Host supply an empty obligations array.
For a changed DAG, supply the affected obligations even if edits is empty.
Request a route rewrite when local edits cannot represent the new graph.
