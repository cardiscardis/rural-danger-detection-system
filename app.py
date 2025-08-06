from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import random
import time
import threading
from datetime import datetime, timedelta
import base64
import io
import requests
import json
from collections import defaultdict, deque
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)
app.config['SECRET_KEY'] = 'rdds-demo-key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Gemma 3 AI Threat Detection
class GemmaThreatDetector:
    def __init__(self):
        self.ollama_url = "http://localhost:11434/api/generate"
        self.model = "gemma2:2b"  # Lightweight Gemma model
        self.threat_history = deque(maxlen=50)  # Track recent threats
        self.threat_frequency = defaultdict(list)  # Track frequency by type
        self.confidence_threshold = 0.7
        
    def check_ollama_available(self):
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=2)
            return response.status_code == 200
        except:
            return False
    
    def analyze_with_gemma(self, scene_description):
        prompt = f"""Analyze this rural/farm scene for safety threats. Respond with JSON only:

Scene: {scene_description}

Detect:
- weapons (guns, knives, dangerous tools)
- intruders (unauthorized people)
- wild_animals (bears, wolves, dangerous animals)

Response format:
{{
  "threat_detected": true/false,
  "threat_type": "weapon/intruder/wild_animal/none",
  "confidence": 0.0-1.0,
  "description": "brief description",
  "urgency": "low/medium/high"
}}"""

        if self.check_ollama_available():
            try:
                response = requests.post(self.ollama_url, json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0.3}
                }, timeout=10)
                
                if response.status_code == 200:
                    result = response.json()
                    return self.parse_gemma_response(result.get('response', ''))
            except Exception as e:
                print(f"Ollama error: {e}")
        
        # Fallback to simulation
        return self.simulate_detection()
    
    def parse_gemma_response(self, response_text):
        try:
            # Extract JSON from response
            start = response_text.find('{')
            end = response_text.rfind('}') + 1
            if start >= 0 and end > start:
                json_str = response_text[start:end]
                data = json.loads(json_str)
                return {
                    'detected': data.get('threat_detected', False),
                    'threat_type': data.get('threat_type', 'none'),
                    'confidence': float(data.get('confidence', 0)),
                    'description': data.get('description', ''),
                    'urgency': data.get('urgency', 'low')
                }
        except:
            pass
        return self.simulate_detection()
    
    def simulate_detection(self):
        # Enhanced simulation for demo
        if random.random() < 0.12:  # 12% chance
            threats = ['weapon', 'intruder', 'wild_animal']
            threat_type = random.choice(threats)
            confidence = random.uniform(0.7, 0.95)
            urgency = random.choice(['medium', 'high']) if confidence > 0.8 else 'low'
            
            descriptions = {
                'weapon': ['Person carrying rifle detected', 'Sharp object identified', 'Potential firearm spotted'],
                'intruder': ['Unauthorized person in restricted area', 'Unknown individual detected', 'Trespasser identified'],
                'wild_animal': ['Large predator detected', 'Dangerous wildlife spotted', 'Wild animal approaching']
            }
            
            return {
                'detected': True,
                'threat_type': threat_type,
                'confidence': confidence,
                'description': random.choice(descriptions[threat_type]),
                'urgency': urgency
            }
        return {'detected': False}
    
    def detect_threats(self, scene_data=None):
        # Generate scene description for Gemma
        scenes = [
            "Rural farm area with barn and equipment",
            "Open field with livestock nearby", 
            "Forest edge near farming property",
            "Farm entrance with vehicles",
            "Storage area with tools and machinery"
        ]
        scene_description = random.choice(scenes)
        
        # Analyze with Gemma
        result = self.analyze_with_gemma(scene_description)
        
        if result['detected']:
            # Add timestamp and location
            threat_data = {
                'detected': True,
                'threat_type': result['threat_type'],
                'confidence': result['confidence'],
                'description': result.get('description', ''),
                'urgency': result.get('urgency', 'medium'),
                'timestamp': datetime.now().isoformat(),
                'location': f"Camera {random.randint(1, 4)}",
                'scene': scene_description
            }
            
            # Track for frequency analysis
            self.threat_history.append(threat_data)
            self.threat_frequency[result['threat_type']].append(datetime.now())
            
            return threat_data
        
        return {'detected': False}
    
    def get_threat_analysis(self):
        """Analyze threat patterns and generate warnings"""
        now = datetime.now()
        recent_window = now - timedelta(minutes=10)
        
        # Count recent threats by type
        recent_threats = defaultdict(int)
        for threat_type, timestamps in self.threat_frequency.items():
            recent_count = sum(1 for ts in timestamps if ts > recent_window)
            recent_threats[threat_type] = recent_count
        
        # Generate warnings based on frequency
        warnings = []
        for threat_type, count in recent_threats.items():
            if count >= 3:
                warnings.append({
                    'type': 'high_frequency',
                    'message': f"High {threat_type} activity detected: {count} incidents in 10 minutes",
                    'severity': 'critical',
                    'recommendation': f"Consider immediate evacuation from {threat_type} zones"
                })
            elif count >= 2:
                warnings.append({
                    'type': 'increased_activity', 
                    'message': f"Increased {threat_type} activity: {count} incidents recently",
                    'severity': 'warning',
                    'recommendation': f"Stay alert for {threat_type} threats"
                })
        
        return {
            'recent_threats': dict(recent_threats),
            'warnings': warnings,
            'total_threats': len(self.threat_history)
        }

detector = GemmaThreatDetector()
camera = None
alerts = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/alerts')
def get_alerts():
    return jsonify(alerts[-10:])  # Last 10 alerts

@app.route('/api/threat-analysis')
def get_threat_analysis():
    return jsonify(detector.get_threat_analysis())

@socketio.on('start_monitoring')
def start_monitoring():
    global camera
    camera = True
    ai_status = "Gemma-3 AI via Ollama" if detector.check_ollama_available() else "Simulation mode"
    emit('system_status', {'message': f'RDDS Active - {ai_status}', 'ai_available': detector.check_ollama_available()})
    threading.Thread(target=simulate_video_feed, daemon=True).start()

@socketio.on('stop_monitoring')
def stop_monitoring():
    global camera
    camera = None



def simulate_video_feed():
    """AI-powered threat detection with Gemma 3"""
    global alerts, camera
    while camera:
        # AI threat detection with Gemma
        threat_result = detector.detect_threats()
        
        if threat_result['detected']:
            alerts.append(threat_result)
            socketio.emit('threat_detected', threat_result)
            
            # Send threat analysis for warnings
            analysis = detector.get_threat_analysis()
            if analysis['warnings']:
                socketio.emit('threat_warning', analysis)
        
        # Send simulation status with AI info
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ai_status = "GEMMA-3 ACTIVE" if detector.check_ollama_available() else "SIMULATION MODE"
        
        socketio.emit('simulation_frame', {
            'timestamp': timestamp,
            'status': 'monitoring',
            'ai_status': ai_status,
            'total_threats': len(alerts)
        })
        
        time.sleep(3)  # Check every 3 seconds for AI processing

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)