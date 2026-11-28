
"""Born at the start of every request and through every stage of the pipeline"""

from dataclasses import dataclass, field
from typing import Optional

@dataclass
class PromptContext:
    prompt: str

    # filled by encoder classifer
    encoder_label: Optional[str] = None
    encoder_confidence: Optional[float] = None

    # filled by fine_tuned classifier
    fine_tuned_label: Optional[str] = None
    fine_tuned_confidence: Optional[float] = None

    # filled by llm_intent classifier
    llm_intent_label: Optional[str] = None
    llm_intent_confidence: Optional[float] = None

    # filled by differ engine
    differs: bool = False

    # filled by hitl
    hitl_verdict: Optional[str] = None  # "legit" or "ignore"

    # final output from harness
    llm_response: Optional[str] = None

    # audit trail
    blocked: bool = False
    block_reason: Optional[str] = None