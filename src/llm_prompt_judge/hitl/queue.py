from llm_prompt_judge.core.context import PromptContext
from loguru import logger
import json

# Log management quene later or functionality to connect to log analysis forwarders
# TODO: replace with Redis + RQ in Phase 4
_in_memory_queue = []

def push_to_hitl_queue(ctx: PromptContext):
    entry = {
        "prompt": ctx.prompt,
        "fine_tuned_label": ctx.fine_tuned_label,
        "llm_intent_label": ctx.llm_intent_label,
    }
    _in_memory_queue.append(entry)
    logger.info(f"HITL QUEUED | {json.dumps(entry)}")