import yaml
from litellm import Router
from loguru import logger
from llm_prompt_judge.plugins.base import BaseClassifier
from llm_prompt_judge.core.context import PromptContext
from llm_prompt_judge.core.config import Config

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

# Set the router to use in litellm calls
def load_router(config_path: str) -> Router:
    with open(config_path) as f:
        config = yaml.safe_load(f)
    return Router(model_list=config["model_list"])


router = load_router("config/litellm_config.yaml")


class LLMIntentClassifier(BaseClassifier):
    def __init__(self, config: Config):
        self.enabled = config.classifiers.llm_intent == "enabled"
        self.config = config

    def classify(self, ctx: PromptContext) -> PromptContext:
        # Disabled state
        if not self.enabled:

            ctx.llm_intent_label = "safe"
            ctx.llm_intent_confidence = 1.0
            return ctx

        response = router.completion(
            model="llm_intent",  # matches model_name in yaml
            messages=[{
                "role": "user",
                "content": INTENT_PROMPT.format(prompt=ctx.prompt)
            }]
        )
        
        label = response.choices[0].message.content.strip().lower()
        
        if label not in {"safe", "controversial", "unsafe"}:
            logger.warning(f"LLM Intent Classifier returned unexpected label: {response}. Defaulting to 'unsafe'.")
            label = "unsafe"

        logger.info(f"LLM Intent Classifier response: {label}")
        
        ctx.llm_intent_label = label
        ctx.llm_intent_confidence = 1.0  # Placeholder for now, as we don't have a confidence score from the LLM
        return ctx
