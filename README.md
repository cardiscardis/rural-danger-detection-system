# RDDS Lite Demo - Rural Danger Detection System

A simplified demonstration of an AI-powered safety monitoring system for rural environments.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- **Optional**: Ollama with Gemma 3 for real AI (see GEMMA_SETUP.md)
- Demo works in simulation mode without Gemma

### Installation & Running (Virtual Environment)

#### Option 1: Automated Setup (Windows)
1. **Double-click `run_demo.bat`** - This will:
   - Create a virtual environment
   - Install dependencies in isolation
   - Start the demo server

#### Option 2: Manual Setup (All Platforms)
1. **Create virtual environment:**
   ```bash
   python -m venv venv
   ```

2. **Activate virtual environment:**
   - Windows: `venv\Scripts\activate.bat`
   - Mac/Linux: `source venv/bin/activate`

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```

5. **Open your browser:**
   Navigate to `http://localhost:5000`

6. **Start monitoring:**
   Click "Start Monitoring" to begin threat detection

7. **Deactivate when done:**
   ```bash
   deactivate
   ```

## 🎯 Demo Features

### AI-Powered Capabilities:
- **Gemma 3 Integration** via Ollama (local) or simulation mode
- **Intelligent Threat Detection**:
  - Weapons detection with context
  - Human intruder identification
  - Wild animal recognition
  - Urgency classification (Low/Medium/High)
- **Frequency Analysis & Warnings**:
  - Pattern recognition for threat escalation
  - Early warning system for high-frequency threats
  - Predictive recommendations
- **Enhanced Alert System**:
  - AI-generated threat descriptions
  - Confidence scoring
  - Scene context analysis
- **Real-time Dashboard** with AI status monitoring

### AI Integration:
- **Automatic Detection**: Ollama + Gemma 3 if available
- **Fallback Mode**: Enhanced simulation if Ollama unavailable
- **Real-time Analysis**: 3-second intervals for AI processing
- **Frequency Warnings**: Automatic alerts for threat patterns

## 🔧 Technical Notes

### Gemma 3 AI Mode (with Ollama)
- **Real AI Analysis**: Actual Gemma 3 language model processing
- **Structured Prompts**: Optimized for rural threat detection
- **JSON Responses**: Parsed for threat type, confidence, urgency
- **Local Processing**: No cloud dependencies

### Simulation Mode (without Ollama)
- **Enhanced Simulation**: Realistic threat scenarios
- **AI-like Responses**: Mimics Gemma output structure
- **Full Functionality**: All features work identically
- **Frequency Analysis**: Pattern detection still active

## 🎮 How to Demo

### Setup Gemma 3 (Optional but Recommended):
1. **Install Ollama**: Follow instructions in `GEMMA_SETUP.md`
2. **Pull Gemma model**: `ollama pull gemma2:2b`
3. **Start Ollama**: `ollama serve`

### Run Demo:
1. **Start the application** and open the web interface
2. **Check AI Status**: Green 🤖 = Gemma active, Yellow 🔄 = Simulation
3. **Click "Start Monitoring"** to activate AI analysis
4. **Observe AI-powered detections** with detailed descriptions
5. **Watch for frequency warnings** when threats increase
6. **Review threat analysis** with urgency levels and recommendations

## 📱 Browser Compatibility

Tested on:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## 🔍 Troubleshooting

### Camera Issues
- If webcam access fails, the demo automatically uses simulation mode
- Check browser permissions for camera access
- Ensure no other applications are using the camera

### Performance
- Demo runs at ~10 FPS for optimal performance
- Reduce frame rate in `app.py` if needed for slower systems

### Port Conflicts
- Default port is 5000
- Change port in `app.py` if 5000 is in use: `socketio.run(app, port=5001)`

## 🏗️ Architecture

```
Browser (React-like UI) ↔ WebSocket ↔ Flask Server ↔ OpenCV ↔ Camera/Simulation
                                           ↓
                                    Threat Detector
                                    (Simulated AI)
```

## 🔮 Next Steps

### Current Gemma 3 Integration:
- ✅ Real AI threat analysis
- ✅ Frequency pattern detection
- ✅ Urgency classification
- ✅ Contextual descriptions

### Full Production System:
- Multiple camera feeds
- SMS/WhatsApp notifications
- Database logging with AI insights
- Fine-tuned Gemma models for rural environments
- Edge deployment on farm hardware
- Mobile app with AI-powered alerts
- Integration with farm management systems

---

**Note**: This is a demonstration version. The actual RDDS system would require proper AI model training, security implementations, and production-grade infrastructure.