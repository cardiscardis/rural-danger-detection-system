# 🔐 Gemma 3n Authentication Guide

## Hugging Face Authentication

### 1. Get Hugging Face Token
1. Go to [huggingface.co](https://huggingface.co)
2. Sign up/Login
3. Go to Settings → Access Tokens
4. Create new token with "Read" permissions
5. Copy the token (starts with `hf_`)

### 2. Request Gemma 3n Access
1. Visit [Gemma 3n model page](https://huggingface.co/google/gemma-3n-e2b-it)
2. Click "Request Access"
3. Fill out the form
4. Wait for approval (usually instant)

### 3. Authentication Methods

#### Option A: Environment Variable
```bash
export HUGGINGFACE_HUB_TOKEN="hf_your_token_here"
```

#### Option B: Login Command
```bash
huggingface-cli login
# Enter your token when prompted
```

#### Option C: Code Authentication
```python
from huggingface_hub import login
login(token="hf_your_token_here")
```

## Updated Code for Non-Kaggle Environments

### Local/Colab Version with Gemma 3n
```python
from huggingface_hub import login
from transformers import AutoProcessor, AutoModelForImageTextToText
import torch

# Authenticate
login(token="hf_your_token_here")  # Replace with your token

# Load Gemma 3n
model_name = "google/gemma-3n-e2b-it"
processor = AutoProcessor.from_pretrained(model_name)
model = AutoModelForImageTextToText.from_pretrained(
    model_name,
    torch_dtype=torch.float16,
    device_map="auto"
)
```

### Ollama Alternative (No Authentication Needed)
```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Pull Gemma 3n (when available)
ollama pull gemma3n:latest
```

## Kaggle vs Other Platforms

### Kaggle (No Auth Needed)
```python
import kagglehub
GEMMA_PATH = kagglehub.model_download("google/gemma-3n/transformers/gemma-3n-e2b-it")
```

### Google Colab (Needs Auth)
```python
from huggingface_hub import login
login()  # Will prompt for token
```

### Local Machine (Needs Auth)
```python
from huggingface_hub import login
login(token="hf_your_token_here")
```

## Troubleshooting

### Access Denied Error
- Ensure you requested access to Gemma 3n model
- Check token has correct permissions
- Wait for approval if still pending

### Token Issues
- Regenerate token if expired
- Use "Read" permission level
- Store securely, don't commit to git

### Model Loading Errors
- Ensure sufficient GPU memory (8GB+ recommended)
- Use `torch_dtype=torch.float16` for memory efficiency
- Try `device_map="auto"` for multi-GPU setups