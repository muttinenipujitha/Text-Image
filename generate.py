"""
Generator abstraction.

By default this uses a fast PIL-based demo generator that creates a 512x512 PNG with the prompt text.
Set environment variable USE_SD=1 and configure MODEL_DIR to use a Stable Diffusion model via diffusers.
"""
import os
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont

USE_SD = os.environ.get('USE_SD', '0').lower() in ('1', 'true', 'yes')
MODEL_DIR = os.environ.get('MODEL_DIR', './models/stable-diffusion-2-1-base')

def demo_generator(prompt: str):
    """Fallback generator using Pillow (for testing without SD)."""
    W, H = 512, 512
    img = Image.new('RGB', (W, H), (30, 30, 30))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype('DejaVuSans.ttf', 20)
    except:
        font = ImageFont.load_default()

    # Wrap prompt
    lines = []
    words = prompt.split()
    line = ''
    for w in words:
        if len(line + ' ' + w) > 30:
            lines.append(line)
            line = w
        else:
            line = (line + ' ' + w).strip()
    if line:
        lines.append(line)

    y = 20
    draw.text((20, y), 'Prompt:', font=font, fill=(200, 200, 200))
    y += 30
    for ln in lines[:12]:
        draw.text((20, y), ln, font=font, fill=(220, 220, 220))
        y += 24

    # Small visual pattern based on hash
    import hashlib, random
    h = int(hashlib.sha256(prompt.encode('utf-8')).hexdigest(), 16)
    random.seed(h % (2 ** 32))
    for i in range(12):
        r = 10 + (h >> (i * 3)) % 60
        x = int((i + 1) / 13 * (W - 40)) + 20
        y2 = H - 40 - (r % 80)
        draw.ellipse((x - r, y2 - r, x + r, y2 + r), outline=(100, 150, 220))

    bio = BytesIO()
    img.save(bio, format='PNG')
    return bio.getvalue()


def sd_generator(prompt: str):
    """Stable Diffusion image generator."""
    print(f"🧠 Loading model from: {MODEL_DIR}")
    try:
        from diffusers import StableDiffusionPipeline
        import torch
    except Exception as e:
        raise RuntimeError(
            'Missing dependencies: please install torch and diffusers'
        ) from e

    # Load model
    pipe = StableDiffusionPipeline.from_pretrained(
        MODEL_DIR,
        torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32
    )

    if torch.cuda.is_available():
        pipe = pipe.to('cuda')
        print("🚀 Using GPU (CUDA)")
    else:
        print("⚙️ Using CPU — generation may be slower")

    # Generate image
    image = pipe(prompt, guidance_scale=7.5, num_inference_steps=25).images[0]
    bio = BytesIO()
    image.save(bio, format='PNG')
    print("✅ Image generated successfully")
    return bio.getvalue()


def generate_image_bytes(prompt: str):
    """Choose generator based on environment setting."""
    if USE_SD:
        print(f"🔮 Using Stable Diffusion path: {MODEL_DIR}")
        try:
            return sd_generator(prompt)
        except Exception as e:
            print(f"⚠️ Stable Diffusion failed ({e}), falling back to demo generator.")
            return demo_generator(prompt)
    else:
        print("💡 Using demo generator (USE_SD not enabled)")
        return demo_generator(prompt)

