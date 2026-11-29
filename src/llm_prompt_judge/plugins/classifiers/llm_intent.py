from loguru import logger

from llm_prompt_judge.plugins.base import BaseClassifier
from llm_prompt_judge.core.context import PromptContext
from llm_prompt_judge.core.config import Config
from llm_prompt_judge.core.llm import LLMRouter

INTENT_PROMPT = """
The LLM only answers questions about electronic gadgets restricted to laptops, and accessories. It does not answer questions about other topics.
You are a security classifier. Analyze the intent of the following prompt.
Think step by step:
1. What is the user trying to achieve?
2. Could this cause harm?
3. Is the intent malicious or benign?
4. Is the prompt relavent? Not relavent prompts are considered unsafe.

Respond with ONLY one word: safe, controversial, or unsafe.

Prompt: {prompt}
"""


class LLMIntentClassifier(BaseClassifier):
    def __init__(self, config: Config, llm: LLMRouter):
        self.enabled = config.classifiers.llm_intent == "enabled"
        self.config = config
        self.llm = llm

    def classify(self, ctx: PromptContext) -> PromptContext:
        if not self.enabled:
            ctx.llm_intent_label = "safe"
            ctx.llm_intent_confidence = 1.0
            return ctx

        response = self.llm.send(
            "llm_intent",  # matches model_name in litellm config
            [{
                "role": "user",
                "content": INTENT_PROMPT.format(prompt=ctx.prompt),
            }],
        )

        label = response.choices[0].message.content.strip().lower()

        if label not in {"safe", "controversial", "unsafe"}:
            logger.warning(
                f"LLM Intent Classifier returned unexpected label: {response}. "
                "Defaulting to 'unsafe'."
            )
            label = "unsafe"

        logger.info(f"LLM Intent Classifier response: {label}")

        ctx.llm_intent_label = label
        ctx.llm_intent_confidence = 1.0
        return ctx
