
"""Every classifier must implement this interface"""

from abc import ABC, abstractmethod
from llm_prompt_judge.core.context import PromptContext

class BaseClassifier(ABC):
    @abstractmethod
    def classify(self, ctx: PromptContext) -> PromptContext:
        """
        Takes context, adds label + confidence, returns context.
        label must be one of: "safe", "controversial", "unsafe"
        """
        pass