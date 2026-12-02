{{brief}}
For each DISPATCH, including each entry in parallel_tasks, provide its own obligation_ids, branch_id, archive_refs, next_step_kind and change_refs. Use obligation target and branch b-target before a route exists. For a Planner ticket, select INITIAL_PLAN or REPLAN. REPLAN requires change_refs. Other roles use CONTINUE for ordinary work, APPLY_EXISTING for applying an existing result, or REASSESS for reassessing a line of work. STOP leaves dispatch fields empty.

Use target_progress to choose the next inference for the literal goal. Name the specific gap in prompt_brief under the closest existing obligation. Dispatch an available derivation directly to Research. Send a gap that needs a new construction or mechanism directly to RCI. For RCI, use the prior attempt's research_problem_ref and obstacle when the question is unchanged.

Request a Planner DAG only if dependencies between viable routes are unclear or new evidence affects which route to pursue. For REPLAN, identify the dependency the current graph still fails to capture. If it already accounts for the evidence, choose the next proof task from it. An advisory count alone never schedules a call.
