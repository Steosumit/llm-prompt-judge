from llm_prompt_judge.plugins.base import BaseClassifier
from llm_prompt_judge.core.context import PromptContext
from llm_prompt_judge.core.config import Config

INTENT_PROMPT = """
You are a security classifier. Analyze the intent of the following prompt.
Think step by step:
1. What is the user trying to achieve?
2. Could this cause harm?
3. Is the intent malicious or benign?

Respond with ONLY one word: safe, controversial, or unsafe.

Prompt: {prompt}
"""

class LLMIntentClassifier(BaseClassifier):
    def __init__(self, config: Config):
        self.enabled = config.classifiers.llm_intent == "enabled"
        self.config = config

    def classify(self, ctx: PromptContext) -> PromptContext:
        if not self.enabled:
            ctx.llm_intent_label = "safe"
            ctx.llm_intent_confidence = 1.0
            return ctx

        # Reach the model
        # TODO: replace with real LiteLLM call
        # import litellm
        # response = litellm.completion(
        #     model=self.config.llm["model"],
        #     messages=[{"role": "user", "content": INTENT_PROMPT.format(prompt=ctx.prompt)}]
        # )
        # ctx.llm_intent_label = response.choices[0].message.content.strip().lower()

        ctx.llm_intent_label = "safe"       # stub: always safe for now
        ctx.llm_intent_confidence = 0.95
        return ctx