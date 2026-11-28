from llm_prompt_judge.core.context import PromptContext
from loguru import logger

def malicious_error(ctx: PromptContext) -> dict:
    ctx.blocked = True
    ctx.block_reason = (
        f"fine_tuned={ctx.fine_tuned_label} "
        f"llm_intent={ctx.llm_intent_label}"
    )
    logger.warning(f"BLOCKED | reason={ctx.block_reason} | prompt={ctx.prompt[:60]}")
    return {
        "status": "error",
        "message": "Error: Malicious prompt detected.",
        "reason": ctx.block_reason
    }