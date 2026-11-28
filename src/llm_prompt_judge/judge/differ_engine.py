from llm_prompt_judge.core.context import PromptContext

def classifications_differ(ctx: PromptContext) -> bool:
    """
    Returns True if fine_tuned and llm_intent disagree.
    Both safe/controversial count as agreement.
    """
    safe_set = {"safe", "controversial", "Yes"}

    fine_tuned_safe = ctx.fine_tuned_label in safe_set
    llm_intent_safe = ctx.llm_intent_label in safe_set

    return fine_tuned_safe != llm_intent_safe