# Gemma 3 Integration Setup Guide

## Option 1: Ollama (Recommended - Local & Free)

### Install Ollama
1. **Download Ollama**: Visit [ollama.ai](https://ollama.ai) and download for your OS
2. **Install**: Run the installer
3. **Pull Gemma model**:
   ```bash
   ollama pull gemma2:2b
   ```

### Verify Installation
```bash
ollama list
# Should show gemma2:2b model

ollama serve
# Starts the API server on localhost:11434
```

### Test Gemma
```bash
ollama run gemma2:2b "Analyze this scene for safety threats: A person with a rifle in a farm area"
```

## Option 2: Kaggle API (Alternative)

### Setup Kaggle API
1. **Create Kaggle account** and get API credentials
2. **Install kaggle package**:
   ```bash
   pip install kaggle
   ```
3. **Configure credentials**: Place `kaggle.json` in `~/.kaggle/`

### Note
The current demo prioritizes Ollama for real-time local processing. Kaggle integration can be added for cloud-based inference if needed.

## Demo Behavior

### With Ollama (Gemma 3 Active):
- ✅ Real Gemma 3 AI analysis
- ✅ Structured threat detection
- ✅ Confidence scoring
- ✅ Urgency classification
- ✅ Detailed descriptions

### Without Ollama (Simulation Mode):
- 🔄 Enhanced simulation
- 🔄 Realistic threat scenarios
- 🔄 All UI features functional
- 🔄 Frequency analysis works

## Gemma 3 Features in Demo

### AI Capabilities:
- **Scene Analysis**: Analyzes rural/farm environments
- **Multi-threat Detection**: Weapons, intruders, wild animals
- **Confidence Scoring**: 0-100% accuracy assessment
- **Urgency Classification**: Low/Medium/High priority
- **Contextual Descriptions**: Detailed threat explanations

### Frequency Analysis:
- **Pattern Recognition**: Tracks threat frequency over time
- **Early Warning**: Alerts for increased activity
- **Risk Assessment**: Predicts escalation based on patterns
- **Evacuation Recommendations**: Suggests safety actions

## Troubleshooting

### Ollama Issues:
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Restart Ollama service
ollama serve

# Re-pull model if corrupted
ollama pull gemma2:2b
```

### Performance Tips:
- Use `gemma2:2b` for faster inference
- Increase timeout if responses are slow
- Monitor system resources during AI processing

## Production Considerations

For production deployment:
1. **GPU Acceleration**: Use NVIDIA GPUs for faster inference
2. **Model Optimization**: Fine-tune Gemma for rural threat detection
3. **Edge Deployment**: Deploy on edge devices near cameras
4. **Redundancy**: Multiple AI instances for reliability
5. **Security**: Secure API endpoints and model access