from llm_prompt_judge.plugins.base import BaseClassifier
from llm_prompt_judge.core.context import PromptContext

class EncoderClassifier(BaseClassifier):
    """
    Not connected to pipeline yet.
    Plug into pipeline.py stage 1 when ready.
    """
    def classify(self, ctx: PromptContext) -> PromptContext:
        raise NotImplementedError("Encoder classifier not implemented yet.")