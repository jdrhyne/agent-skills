# Optional local inference

For short, non-sensitive triage, an operator can select a model already running on the same machine. Confirm the selected model actually runs locally; some loopback servers can forward requests to cloud providers. The helper targets IPv4 loopback directly. Supply the port of the chosen server, such as 11434 for Ollama or 1234 for LM Studio if configured that way. It uses the OpenAI-compatible endpoints documented by [Ollama](https://docs.ollama.com/api/openai-compatibility) and [LM Studio](https://lmstudio.ai/docs/developer/openai-compat).

```sh
python3 "$SKILL_DIR/scripts/local_model_hook.py" --port 11434 probe
printf '%s\n' 'Summarize: the fixture passed after handling empty input.' |
  python3 "$SKILL_DIR/scripts/local_model_hook.py" --port 11434 run --model "$LOCAL_MODEL"
```

The probe lists model identifiers. Select one explicitly for inference. A failed request or empty answer exits nonzero. Continue with the current agent's ordinary reasoning. Use redacted input and an already configured local model. No backend is contacted until this helper is invoked.
