from pydantic import BaseModel, Field
import yaml

class HITLConfig(BaseModel):
    on_differ: bool
    record_ignored: bool

class ClassifierConfig(BaseModel):
    fine_tuned: str
    llm_intent: str
    encoder: str

class Config(BaseModel):
    classifiers: ClassifierConfig
    output_filter: str
    hitl: HITLConfig
    harness: dict = Field(default_factory=dict)
    llm: dict = Field(default_factory=dict)

def load_config(path: str) -> Config:
    with open(path) as f:
        raw = yaml.safe_load(f)
    return Config(**raw)