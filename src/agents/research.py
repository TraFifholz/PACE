"""Research role: fixed instructions, current task assembly and execution."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from pace.agents.director.context import task_context
from pace.agents.prompt_composer import (
    build_specialist_assembly,
    delivery_instruction,
    specialist_instructions,
)
from pace.runtime.prompts import standard_workflow


def build_instructions(
    *, workdir: Path, resources: Path, mode: str | None = None
) -> str:
    return specialist_instructions(
        workdir=workdir,
        role="RESEARCH",
        resources=resources,
        role_ref="research/role.md",
        guides=not standard_workflow(workdir),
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
    return build_specialist_assembly(
        frozen=frozen,
        workdir=workdir,
        decision=decision,
        target_contract_id=target_contract_id,
        output_ref=output_ref,
        manifest_ref=manifest_ref,
        role_ref="research/role.md",
        delivery_task=delivery_instruction(workdir, frozen, with_reporter=True),
    )
