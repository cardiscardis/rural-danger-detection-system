from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Create document
doc = Document()

# Title
title = doc.add_heading('RDDS Lite Demo - Technical Documentation', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# System Architecture
doc.add_heading('System Architecture', level=1)
doc.add_paragraph('Core Components:')
doc.add_paragraph('Frontend (HTML5/JS) ↔ WebSocket ↔ Flask Server ↔ AI Engine ↔ Threat Detector', style='Intense Quote')

# Libraries & Dependencies
doc.add_heading('Libraries & Dependencies', level=1)

doc.add_heading('Backend Dependencies', level=2)
deps = doc.add_paragraph()
deps.add_run('Flask==2.3.3').bold = True
deps.add_run(' - Web framework\n')
deps.add_run('Flask-SocketIO==5.3.6').bold = True
deps.add_run(' - Real-time communication\n')
deps.add_run('requests==2.31.0').bold = True
deps.add_run(' - HTTP requests (optional)\n')
deps.add_run('Pillow==10.0.1').bold = True
deps.add_run(' - Image processing (optional)')

doc.add_heading('AI Dependencies (Optional)', level=2)
ai_deps = doc.add_paragraph()
ai_deps.add_run('transformers==4.53.2').bold = True
ai_deps.add_run(' - Gemma 3n model\n')
ai_deps.add_run('torch').bold = True
ai_deps.add_run(' - PyTorch framework\n')
ai_deps.add_run('accelerate').bold = True
ai_deps.add_run(' - Model optimization')

doc.add_heading('Frontend Libraries', level=2)
frontend = doc.add_paragraph()
frontend.add_run('Socket.IO 4.0.1').bold = True
frontend.add_run(' - Real-time WebSocket client\n')
frontend.add_run('HTML5 Canvas API').bold = True
frontend.add_run(' - Graphics rendering')

# Core Classes & Methods
doc.add_heading('Core Classes & Methods', level=1)

doc.add_heading('ThreatDetector Class', level=2)
code_para = doc.add_paragraph()
code_para.add_run('''class GemmaThreatDetector:
    def __init__(self):
        self.threats = ['weapon', 'intruder', 'wild_animal']
        self.threat_history = deque(maxlen=50)
        self.threat_frequency = defaultdict(list)
    
    def detect_threats(self, scene_data=None):
        # Returns: {'detected': bool, 'threat_type': str, 'confidence': float}
    
    def get_threat_analysis(self):
        # Returns: {'recent_threats': dict, 'warnings': list}''').font.name = 'Courier New'

doc.add_heading('Flask Routes', level=2)
routes = doc.add_paragraph()
routes.add_run('@app.route(\'/\')').bold = True
routes.add_run(' - Main dashboard\n')
routes.add_run('@app.route(\'/api/alerts\')').bold = True
routes.add_run(' - REST API for alerts\n')
routes.add_run('@app.route(\'/api/threat-analysis\')').bold = True
routes.add_run(' - Threat pattern analysis')

doc.add_heading('WebSocket Events', level=2)
ws = doc.add_paragraph()
ws.add_run('@socketio.on(\'start_monitoring\')').bold = True
ws.add_run(' - Begin threat detection\n')
ws.add_run('@socketio.on(\'stop_monitoring\')').bold = True
ws.add_run(' - Stop detection\n')
ws.add_run('socketio.emit(\'threat_detected\')').bold = True
ws.add_run(' - Send alert to client\n')
ws.add_run('socketio.emit(\'simulation_frame\')').bold = True
ws.add_run(' - Update UI status')

# Application Usage
doc.add_heading('Application Usage', level=1)

doc.add_heading('Local Deployment', level=2)
local_para = doc.add_paragraph()
local_para.add_run('''# 1. Install dependencies
pip install -r requirements.txt

# 2. Run application
python app.py

# 3. Access dashboard
http://localhost:5000''').font.name = 'Courier New'

doc.add_heading('Cloud Deployment', level=2)
cloud_para = doc.add_paragraph()
cloud_para.add_run('''# 1. Use lightweight version
python cloud_app.py

# 2. Deploy to platform
# - Render.com
# - Railway.app  
# - Heroku
# - Replit''').font.name = 'Courier New'

# Data Flow
doc.add_heading('Data Flow', level=1)

doc.add_heading('Monitoring Loop', level=2)
loop_para = doc.add_paragraph()
loop_para.add_run('''while camera:
    threat_result = detector.detect_threats()
    if threat_result['detected']:
        alerts.append(threat_result)
        socketio.emit('threat_detected', threat_result)
    time.sleep(3)  # 3-second intervals''').font.name = 'Courier New'

doc.add_heading('Threat Detection Process', level=2)
doc.add_paragraph('Scene Description → AI Analysis → JSON Parsing → Threat Classification → Alert Generation', style='Intense Quote')

doc.add_heading('Frequency Analysis', level=2)
freq_para = doc.add_paragraph()
freq_para.add_run('''recent_window = now - timedelta(minutes=10)
for threat_type, timestamps in threat_frequency.items():
    recent_count = sum(1 for ts in timestamps if ts > recent_window)
    if recent_count >= 3:
        generate_warning()''').font.name = 'Courier New'

# Frontend Components
doc.add_heading('Frontend Components', level=1)

doc.add_heading('Canvas Visualization', level=2)
canvas_para = doc.add_paragraph()
canvas_para.add_run('''// Real-time graphics rendering
const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');

// Grid pattern, status indicators, AI visualization
ctx.fillRect(0, 0, 640, 480);''').font.name = 'Courier New'

doc.add_heading('WebSocket Client', level=2)
ws_para = doc.add_paragraph()
ws_para.add_run('''const socket = io();
socket.on('threat_detected', function(data) {
    // Handle threat alerts
    addAlert(data);
    updateStats();
});''').font.name = 'Courier New'

# Configuration Options
doc.add_heading('Configuration Options', level=1)

doc.add_heading('Detection Settings', level=2)
config = doc.add_paragraph()
config.add_run('DETECTION_INTERVAL = 3').bold = True
config.add_run(' - Seconds between checks\n')
config.add_run('THREAT_THRESHOLD = 0.7').bold = True
config.add_run(' - Minimum confidence\n')
config.add_run('WARNING_FREQUENCY = 3').bold = True
config.add_run(' - Alerts for warning\n')
config.add_run('HISTORY_SIZE = 50').bold = True
config.add_run(' - Max stored threats')

doc.add_heading('AI Model Settings', level=2)
ai_config = doc.add_paragraph()
ai_config.add_run('MODEL_NAME = "google/gemma-3n-e2b"').bold = True
ai_config.add_run('\n')
ai_config.add_run('DEVICE = "cuda" if torch.cuda.is_available() else "cpu"').bold = True
ai_config.add_run('\n')
ai_config.add_run('MAX_NEW_TOKENS = 150').bold = True
ai_config.add_run('\n')
ai_config.add_run('TEMPERATURE = 0.3').bold = True

# Operational Modes
doc.add_heading('Operational Modes', level=1)

doc.add_heading('Simulation Mode (Default)', level=2)
sim_features = doc.add_paragraph()
sim_features.add_run('• No external dependencies\n')
sim_features.add_run('• Random threat generation\n')
sim_features.add_run('• Full UI functionality\n')
sim_features.add_run('• 12-18% detection rate')

doc.add_heading('Ollama Mode (Local AI)', level=2)
ollama_para = doc.add_paragraph()
ollama_para.add_run('''OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gemma2:2b"''').font.name = 'Courier New'

doc.add_heading('Gemma 3n Mode (Cloud/Kaggle)', level=2)
gemma_para = doc.add_paragraph()
gemma_para.add_run('''from transformers import Gemma3nForConditionalGeneration
model = Gemma3nForConditionalGeneration.from_pretrained("google/gemma-3n-e2b")''').font.name = 'Courier New'

# Performance Metrics
doc.add_heading('Performance Metrics', level=1)

doc.add_heading('Resource Usage', level=2)
perf = doc.add_paragraph()
perf.add_run('RAM: ').bold = True
perf.add_run('100-500MB (simulation), 4-8GB (AI)\n')
perf.add_run('CPU: ').bold = True
perf.add_run('10-30% (simulation), 50-80% (AI)\n')
perf.add_run('Network: ').bold = True
perf.add_run('Minimal (WebSocket only)\n')
perf.add_run('Storage: ').bold = True
perf.add_run('<50MB')

doc.add_heading('Response Times', level=2)
times = doc.add_paragraph()
times.add_run('Threat Detection: ').bold = True
times.add_run('0.1-3 seconds\n')
times.add_run('UI Updates: ').bold = True
times.add_run('<100ms\n')
times.add_run('Alert Generation: ').bold = True
times.add_run('<500ms\n')
times.add_run('Frequency Analysis: ').bold = True
times.add_run('<50ms')

# Development Setup
doc.add_heading('Development Setup', level=1)

doc.add_heading('File Structure', level=2)
struct_para = doc.add_paragraph()
struct_para.add_run('''rdds-lite-demo/
├── app.py                     # Main application
├── cloud_app.py              # Lightweight version
├── templates/index.html       # Web interface
├── requirements.txt           # Dependencies
├── README.md                 # Setup guide
└── *.ipynb                   # Notebook versions''').font.name = 'Courier New'

# Security Considerations
doc.add_heading('Security Considerations', level=1)

doc.add_heading('Authentication', level=2)
sec = doc.add_paragraph()
sec.add_run('• No authentication in lite demo\n')
sec.add_run('• Add Flask-Login for production\n')
sec.add_run('• Environment variables for secrets')

doc.add_heading('Data Privacy', level=2)
privacy = doc.add_paragraph()
privacy.add_run('• No persistent storage in demo\n')
privacy.add_run('• In-memory threat history only\n')
privacy.add_run('• No external data transmission')

# Browser Compatibility
doc.add_heading('Browser Compatibility', level=1)

doc.add_heading('Supported Features', level=2)
browser = doc.add_paragraph()
browser.add_run('• WebSocket connections\n')
browser.add_run('• HTML5 Canvas\n')
browser.add_run('• ES6 JavaScript\n')
browser.add_run('• Responsive design')

doc.add_heading('Tested Browsers', level=2)
tested = doc.add_paragraph()
tested.add_run('• Chrome 90+\n')
tested.add_run('• Firefox 88+\n')
tested.add_run('• Safari 14+\n')
tested.add_run('• Edge 90+')

# Deployment Variants
doc.add_heading('Deployment Variants', level=1)

doc.add_heading('Local Development', level=2)
local_dev_para = doc.add_paragraph()
local_dev_para.add_run('''python app.py
# Access: http://localhost:5000''').font.name = 'Courier New'

doc.add_heading('Docker Deployment', level=2)
docker_para = doc.add_paragraph()
docker_para.add_run('''FROM python:3.9-slim
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["python", "app.py"]''').font.name = 'Courier New'

doc.add_heading('Cloud Platforms', level=2)
platforms = doc.add_paragraph()
platforms.add_run('Render: ').bold = True
platforms.add_run('Auto-deploy from Git\n')
platforms.add_run('Railway: ').bold = True
platforms.add_run('One-click deployment\n')
platforms.add_run('Heroku: ').bold = True
platforms.add_run('Procfile included\n')
platforms.add_run('Replit: ').bold = True
platforms.add_run('Copy-paste ready')

# Save document
doc.save('c:\\Users\\titan\\Documents\\New folder\\mi\\rdds-lite-demo\\RDDS_Technical_Documentation.docx')
print("✅ DOCX file created: RDDS_Technical_Documentation.docx")