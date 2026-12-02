"""Prover role: fixed instructions, current task assembly and execution."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from pace.agents.director.context import task_context
from pace.agents.prompt_composer import (
    build_specialist_assembly,
    delivery_instruction,
    specialist_instructions,
)
from pace.runtime.prompts import render_prompt_template, scoped_finding_review, standard_research


def build_instructions(
    *, workdir: Path, resources: Path, mode: str | None = None
) -> str:
    return specialist_instructions(
        workdir=workdir,
        role="WHOLE_PROVER",
        resources=resources,
        role_ref="prover/direct.md" if mode == "proof" else "prover/research.md",
        shared=mode != "proof",
    )


def build_prompt(
    *,
    workdir: Path,
    decision: Any,
    target_contract_id: str,
    output_ref: str,
    manifest_ref: str,
):
    frozen = task_context(workdir, output_ref)
    required = set(frozen.get("required_refs", ()))
    ref, extra_task = compose_dependency_task(
        workdir=workdir,
        output_ref=output_ref,
        target_contract_id=target_contract_id,
        selected_dependencies=[row["source_ref"] for row in frozen.get("bindings", ()) if row["ref"] in required],
    )
    delivery = ""
    if not standard_research(workdir):
        delivery = delivery_instruction(workdir, frozen, with_reporter=True)
    return build_specialist_assembly(
        frozen=frozen,
        workdir=workdir,
        decision=decision,
        target_contract_id=target_contract_id,
        output_ref=output_ref,
        manifest_ref=manifest_ref,
        role_ref="prover/research.md",
        extra_inputs=(ref,),
        extra_task=extra_task,
        delivery_task=delivery,
    )



def compose_dependency_task(**kwargs: Any) -> tuple[str, str]:
    from pace.artifacts.results import write_dependency_manifest

    lean = standard_research(kwargs["workdir"])
    ref, entries = write_dependency_manifest(**kwargs, pin_versions=lean)
    if entries and scoped_finding_review(kwargs["workdir"]):
        return ref, (
            f"The Host's versioned dependency index is `{ref}`. An application entry covers only "
            "the named obligation or its commissioned use, with the recorded premises and limits. Use the original and the checked scope, "
            "cite the relevant section, and prove any new connection."
        )
    if lean:
        return ref, (f"Selected checked dependencies and their versioned receipts: `{ref}`."
                     if entries else "No checked finding dependency was selected.")
    rows = [
        f"| {row['finding_id']} | `{row['source_ref']}` lines 1–{row['source_lines'][1]} | `{row['verification_ref']}` |"
        for row in entries
    ]
    if not rows:
        rows = ["| None | No checked finding dependency is available. | — |"]
    return ref, render_prompt_template(
        "prover/dependencies.md",
        workdir=kwargs["workdir"],
        table="\n".join(rows),
        manifest_ref=ref,
    )
