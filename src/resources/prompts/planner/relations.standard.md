{{common}}

Write `{{folder}}/route_relations.json`. The Host fills schema_version (`route_relations/v1`) and change_ref (this Planner manuscript). The Director's change_refs are the evidence for the work order. Write {"obligations":[]} when the graph needs no structural change.

The first proof plan may already have required outcomes from Framer. Reuse
their IDs and scoped statements. Expand competing routes beneath the relevant
outcome. Retain its necessary outcome prerequisites in each alternative.

Give each new or redefined claim a stable id and kind (TARGET_REQUIRED or ROUTE_SUFFICIENT). Use parent_ids for the intended goals, including target for top-level claims. Use premise_groups for proposed proof dependencies. For example, [["L","A"],["L","B"]] proposes that L with A, or L with B, suffices for the same scoped claim. Use one group for requirements needed together and [] for a leaf. Parent IDs and members of each group name distinct existing or simultaneously declared nodes.

The defaults for branch_id and statement_ref are the assigned branch and this manuscript. When scope_ref is omitted it uses the statement file and, unless separately specified, its locator. Supply the original source fields for definitions retained from an earlier route. Use plain file paths and separate statement_locator or scope_locator fields for exact #anchors.

For an existing node whose definition stays fixed, write just its id and the changed parent_ids, premise_groups or disposition. Each supplied list replaces the corresponding list. The Host inherits everything else from the dispatched graph, including the registered kind and exact source passages. For a changed statement or scope give the full declaration with the revised source. A new downstream use leaves the lemma's own review in force and still needs a proof at its consumer.

For a new open node, omit disposition. To defer, supersede or reopen a route for work, set disposition to DEFERRED, SUPERSEDED or OPEN. The cumulative index shows the Host's status, version and bindings for reading. Director's route_premises summarizes the alternatives for dispatch. Write the underlying premise_groups when changing an edge. The Host computes current versions, bindings and proof status from the submission and independent reviews.

Edit only existing IDs named in the work order. New nodes belong to the assigned branch. Reference other nodes by ID in parent_ids or premise_groups without redeclaring them.
