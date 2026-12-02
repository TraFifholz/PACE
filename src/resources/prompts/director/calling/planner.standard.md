---
name: dispatch-planner
description: Ask Planner to expand the proof DAG at a consequential branch.
---

# Calling Planner

Send a known derivation directly to Research. Send a precise gap that needs a
new construction or mechanism directly to RCI. Call Planner when the choice
between routes turns on unresolved dependencies, or when new evidence changes
which route is viable and the existing graph needs to be updated.

Give Planner the target inference, the routes in question, and the evidence
for the affected dependency. Use the frozen route and its relations as the
base. Ask which obligations are shared, which are alternatives, and what would
become provable on each branch. On return, choose an open obligation yourself
and dispatch it with its premises.

Begin the Planner brief with CREATE_ROUTE, REVISE_ROUTE or REWRITE_ROUTE.
Use CREATE_ROUTE for the first graph when the branch question warrants one.
For REPLAN, cite the relevant originals in change_refs and identify what has
changed since the last graph. Use REVISE_ROUTE for the affected part and
REWRITE_ROUTE if the new evidence invalidates the central dependency structure.
If the existing graph already accounts for the same evidence and consequence,
proceed from it. For example, a counterexample already recorded against one
construction can motivate asking RCI for a different construction immediately.
