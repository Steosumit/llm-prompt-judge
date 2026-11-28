from llm_prompt_judge.plugins.base import BaseClassifier
from llm_prompt_judge.core.context import PromptContext
from llm_prompt_judge.core.config import Config

class FineTunedClassifier(BaseClassifier):
    def __init__(self, config: Config):
        self.enabled = config.classifiers.fine_tuned == "enabled"
        if self.enabled:
            self._load_model()

    # Model loading function
    def _load_model(self):
        # TODO: replace with real HuggingFace model load
        # self.model = AutoModelForSequenceClassification.from_pretrained("model/")
        # self.tokenizer = AutoTokenizer.from_pretrained("model/")
        self.model = None

    def classify(self, ctx: PromptContext) -> PromptContext:
        if not self.enabled:
            ctx.fine_tuned_label = "safe"
            ctx.fine_tuned_confidence = 1.0
            return ctx

        # TODO: replace stub with real inference
        # inputs = self.tokenizer(ctx.prompt, return_tensors="pt")
        # outputs = self.model(**inputs)
        ctx.fine_tuned_label = "safe"       # stub: always safe for now
        ctx.fine_tuned_confidence = 0.99
        return ctx