# Helper to download a model using huggingface_hub (requires huggingface-cli login)
import argparse
from huggingface_hub import snapshot_download

parser = argparse.ArgumentParser()
parser.add_argument('--model', required=True, help='Model id on Hugging Face (e.g. runwayml/stable-diffusion-v1-5)')
parser.add_argument('--output_dir', default='./models/sd-v1-5')
args = parser.parse_args()

print('Downloading', args.model, 'to', args.output_dir)
snapshot_download(repo_id=args.model, local_dir=args.output_dir, allow_patterns=["*.bin","*.safetensors","*.json","*.yaml","*.pt","*.ckpt","*vocab*","*tokenizer*","*.onnx"], ignore_patterns=["*.lock"])
print('Done.')
