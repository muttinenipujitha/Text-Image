# GenAI Text-to-Image Demo (Realtime)

This repository provides:
- a lightweight **realtime demo** (FastAPI + WebSocket + simple HTML client) that generates images from text prompts instantly using a small, local demo generator (no large models required).
- optional integration instructions to plug in a real model (Stable Diffusion via Hugging Face `diffusers`) for full-quality text-to-image synthesis.
- scripts to download model weights and run locally.

**Why this structure**
- Immediate demo that works offline and quickly.
- Clear instructions to upgrade to a production-quality model if you have GPU and storage.

## Quick start (demo, immediate)
1. Create a Python virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .\.venv\Scripts\activate     # Windows (PowerShell)
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   python app.py
   ```
4. Open the demo UI:
   - In browser open `http://localhost:8000/` to use the realtime prompt UI.

The demo generator creates a 512x512 PNG with the prompt rendered on it (fast, no model).

## Upgrading to a real model (Stable Diffusion)
To use a real text-to-image model (example: Stable Diffusion from Hugging Face), follow these extra steps:

1. Install heavier deps (ensure you have a suitable GPU & drivers):
   ```bash
   pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118   # example for CUDA 11.8
   pip install diffusers transformers accelerate safetensors
   ```

2. Download a model (example):
   ```bash
   # Choose a model id from Hugging Face (e.g., run in terminal after login)
   huggingface-cli login
   python scripts/download_model.py --model "runwayml/stable-diffusion-v1-5" --output_dir ./models/sd-v1-5
   ```

3. In `generate.py` set `USE_STABLE_DIFFUSION = True` (or set env var `USE_SD=1`) and ensure `MODEL_DIR` points to the downloaded model.

4. Restart the server. Prompts will be processed with the real model (much slower, GPU recommended).

## Files in this project
- `app.py` - FastAPI realtime server with a simple WebSocket for prompt -> image flow and HTTP endpoints.
- `generate.py` - generator abstraction: demo generator (PIL) + optional Stable Diffusion hook.
- `static/index.html` - simple realtime client UI.
- `requirements.txt` - Python dependencies for demo.
- `scripts/download_model.py` - helper to download model weights (requires huggingface CLI login).
- `README.md` - this file.

## Notes & Troubleshooting
- If you plan to use a real model, ensure you have enough disk space (several GB) and a CUDA-capable GPU for reasonable latency.
- The demo runs on CPU and is safe to try on laptops.
- For production, containerize (Dockerfile included in repo) and deploy to your cloud provider (OCI, GCP, AWS, etc).

Enjoy! 🚀
