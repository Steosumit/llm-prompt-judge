"""LAYA output filter placeholder."""

from llm_prompt_judge.core.context import PromptContext


def output_filter(ctx: PromptContext) -> PromptContext:
    """Return the context unchanged until LAYA is wired in."""
    return ctx
