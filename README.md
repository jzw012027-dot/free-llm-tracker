# Free LLM Tracker

**Which LLMs can you call for free right now?** This repo tracks it — updated automatically, every day.

Free tiers change constantly: models get added, quotas shrink, "free" endpoints quietly disappear. Instead of checking a dozen pricing pages, watch this repo. A GitHub Action re-scans OpenRouter's public catalogue daily and refreshes the table below, and the same data is published as JSON for your own scripts.

⭐ Star / watch this repo if you want the changes to come to you.

## Free models on OpenRouter (auto-updated daily)

<!-- FREE-MODELS-START -->

_Last updated: 2026-12-25 09:07 UTC · 18 free models on OpenRouter_

| Model | Context | Modality |
| --- | --- | --- |
| [Prime Intellect: INTELLECT-4 (free)](https://openrouter.ai/prime-intellect/intellect-4:free) | 1.05M | text->text |
| [Google: Lyria 4](https://openrouter.ai/google/lyria-4) | 1.05M | text+audio->text+audio |
| [Particle AI: Particle-1 (free)](https://openrouter.ai/particle-ai/particle-1:free) | 1.05M | text+image->text |
| [Z.ai: GLM Latest (free)](https://openrouter.ai/~z-ai/glm-latest:free) | 1.05M | text->text |
| [Z.ai: GLM 5.3 (free)](https://openrouter.ai/z-ai/glm-5.3:free) | 1.05M | text->text |
| [Google: Lyria 3 Pro Preview](https://openrouter.ai/google/lyria-3-pro-preview) | 1.05M | text+image->text+audio |
| [Google: Lyria 3 Clip Preview](https://openrouter.ai/google/lyria-3-clip-preview) | 1.05M | text+image->text+audio |
| [ScaleDown: Toolcall (free)](https://openrouter.ai/scaledown/toolcall:free) | 1M | text->text |
| [NVIDIA: Nemotron 3.5 Super VL (free)](https://openrouter.ai/nvidia/nemotron-3.5-super-vl:free) | 1M | text+image+video->text |
| [NVIDIA: Nemotron 3.5 Lightning (free)](https://openrouter.ai/nvidia/nemotron-3.5-lightning:free) | 1M | text->text |
| [NVIDIA: Nemotron 3 Ultra (free)](https://openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b:free) | 1M | text->text |
| [Recursive: Flint Latest (free)](https://openrouter.ai/~recursive/flint-latest:free) | 262K | text->text |
| [Recursive: Flint 1.1 (free)](https://openrouter.ai/recursive/flint-v1.1:free) | 262K | text->text |
| [LiquidAI: LFM3-1.7B (free)](https://openrouter.ai/liquid/lfm-3-1.7b:free) | 262K | text->text |
| [Google: Gemma 4 26B A4B  (free)](https://openrouter.ai/google/gemma-4-26b-a4b-it:free) | 262K | text+image+video->text |
| [Google: Gemma 4 31B (free)](https://openrouter.ai/google/gemma-4-31b-it:free) | 262K | text+image+video->text |
| [NVIDIA: Nemotron 3 Nano Omni (free)](https://openrouter.ai/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free) | 256K | text+image+audio+video->text |
| [Free Models Router](https://openrouter.ai/openrouter/free) | 200K | text+image->text |

<!-- FREE-MODELS-END -->

## Other free tiers worth knowing

Hand-maintained. Quotas change often — always check the provider before building on a free tier.

| Provider | What's free | Link |
| --- | --- | --- |
| Google AI Studio | Gemini models with a free API tier and daily quotas | https://aistudio.google.com |
| Groq | Free tier with very fast inference on open models | https://console.groq.com |
| Cerebras | Free tier for select models on wafer-scale hardware | https://cloud.cerebras.ai |
| GitHub Models | Free API access to many frontier models, rate-limited | https://github.com/marketplace/models |
| Cloudflare Workers AI | Daily free allocation of inference units | https://developers.cloudflare.com/workers-ai |
| Mistral AI | Free "Experiment" tier in La Plateforme | https://console.mistral.ai |
| SambaNova Cloud | Free tier for fast open-model inference | https://cloud.sambanova.ai |
| Hugging Face | Monthly free credits for Inference Providers | https://huggingface.co |

## Use the data

The machine-readable list lives at [`data/free-models.json`](data/free-models.json):

```text
https://raw.githubusercontent.com/jzw012027-dot/free-llm-tracker/main/data/free-models.json
```

```json
{
  "updated_at": "2026-01-01T02:17:00Z",
  "source": "https://openrouter.ai/api/v1/models",
  "count": 42,
  "models": [
    { "id": "some/model:free", "name": "Some Model", "context_length": 128000, "modality": "text->text" }
  ]
}
```

## How it works

- [`scripts/update.py`](scripts/update.py) (Python 3, standard library only, no API key) fetches OpenRouter's public model catalogue.
- A model counts as free when both its prompt and completion prices are exactly 0.
- [`.github/workflows/update.yml`](.github/workflows/update.yml) runs the script daily at 02:17 UTC and commits any changes, so the table and JSON are never more than a day stale.

Run it yourself:

```bash
python3 scripts/update.py
```

## Contributing

Found a free tier that's missing, or one that quietly died? Open an issue or a PR — the curated table above is edited by hand, everything else is generated.

## Disclaimer

Free tiers are offered at each provider's discretion and can change or end at any time. This tracker reflects the public catalogue at scan time; it is not affiliated with OpenRouter or any listed provider.

## License

[MIT](LICENSE)
