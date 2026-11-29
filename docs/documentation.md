# Directory Structure

```
src/the-judge/
    ├── main.py
    ├── config/
    │   └── judge_config.yaml: quickly edits configuration
    ├── core/
    │   ├── config.py: loads yaml config to dictionary
    │   ├── context.py: the data schemas that flows through the pipeline
    │   ├── errors.py: handles errors including malicious detection
    │   └── pipeline.py: handles the sequence of functions
    ├── plugins/
    │   ├── base.py: abstract classes
    │   ├── classifiers/  : classifier codes
    │   │   ├── fine_tuned.py
    │   │   ├── llm_intent.py
    │   │   └── encoder.py          # stub
    │   └── output_filters/
    │       └── laya.py             # stub
    ├── judge/
    │   ├── differ_engine.py  : handles conflict in classifier dicissions
    │   └── hitl/
    │       └── queue.py  : HITL queue handling
    └── harness/
        └── llm_runner.py  : out post connection the harness where prompt is sent
```

# Test the whole code end to end

## Start the ollama prompt guard server

```
z tmc_chatbot_securing_ai (using zoxide, this is for personal setup only)
docker compose up -d ollama
```

## Run the pipeline from main.py

```bash
uv run python -m llm_prompt_judge.main
```