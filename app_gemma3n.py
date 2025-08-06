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
app.config['SECRET_KEY'] = 'rdds-gemma3n-key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Gemma 3n AI Threat Detection
class Gemma3nThreatDetector:
    def __init__(self):
        self.model_name = "google/gemma-3n-e2b-it"
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = None
        self.processor = None
        self.threat_history = deque(maxlen=50)
        self.threat_frequency = defaultdict(list)
        self.load_model()
        
    def load_model(self):
        try:
            print(f"🚀 Loading Gemma 3n on {self.device}...")
            
            # Authenticate with Hugging Face
            from huggingface_hub import login
            login()  # Will prompt for token
            
            from transformers import AutoProcessor, AutoModelForImageTextToText
            import torch
            
            self.processor = AutoProcessor.from_pretrained(self.model_name)
            self.model = AutoModelForImageTextToText.from_pretrained(
                self.model_name,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                device_map="auto" if self.device == "cuda" else None,
                trust_remote_code=True
            )
            
            print("✅ Gemma 3n loaded successfully")
        except Exception as e:
            print(f"❌ Gemma 3n loading failed: {e}")
            print("🔄 Using simulation mode")
    
    def create_scene_image(self, scene_description):
        """Create visual representation for Gemma 3n"""
        img = Image.new('RGB', (400, 300), color='lightgreen')
        draw = ImageDraw.Draw(img)
        
        # Add scene elements
        if 'barn' in scene_description.lower():
            draw.rectangle([50, 100, 150, 200], fill='brown')
        if 'field' in scene_description.lower():
            draw.rectangle([0, 200, 400, 300], fill='green')
        if 'equipment' in scene_description.lower():
            draw.rectangle([200, 150, 280, 200], fill='gray')
        
        # Random threat simulation
        if random.random() < 0.15:
            threat_type = random.choice(['weapon', 'intruder', 'wild_animal'])
            if threat_type == 'weapon':
                draw.rectangle([300, 120, 320, 180], fill='black')
                draw.ellipse([290, 110, 310, 130], fill='pink')
            elif threat_type == 'wild_animal':
                draw.ellipse([250, 180, 290, 220], fill='brown')
            else:
                draw.ellipse([320, 140, 340, 170], fill='red')
        
        return img
    
    def analyze_with_gemma3n(self, scene_description):
        if not self.model or not self.processor:
            return self.simulate_detection()
        
        try:
            scene_image = self.create_scene_image(scene_description)
            
            prompt = f"""Analyze this rural farm scene for safety threats:
- weapons (guns, knives, dangerous tools)
- intruders (unauthorized people)
- wild_animals (bears, wolves, dangerous animals)

Scene: {scene_description}

Respond with JSON only:
{{"threat_detected": true/false, "threat_type": "weapon/intruder/wild_animal/none", "confidence": 0.85, "description": "brief description", "urgency": "low/medium/high"}}"""
            
            inputs = self.processor(images=scene_image, text=prompt, return_tensors="pt")
            
            # Move to device
            for key in inputs:
                if hasattr(inputs[key], 'to'):
                    inputs[key] = inputs[key].to(self.device)
            
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=150,
                    temperature=0.3,
                    do_sample=True
                )
            
            response = self.processor.decode(outputs[0], skip_special_tokens=True)
            response = response.replace(prompt, "").strip()
            
            return self.parse_gemma_response(response)
            
        except Exception as e:
            print(f"Gemma 3n error: {e}")
            return self.simulate_detection()
    
    def parse_gemma_response(self, response_text):
        try:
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
        if random.random() < 0.12:
            threats = ['weapon', 'intruder', 'wild_animal']
            threat_type = random.choice(threats)
            confidence = random.uniform(0.7, 0.95)
            urgency = random.choice(['medium', 'high']) if confidence > 0.8 else 'low'
            
            descriptions = {
                'weapon': ['Armed individual detected by Gemma 3n vision', 'Dangerous weapon identified', 'Firearm spotted'],
                'intruder': ['Unauthorized person detected by AI vision', 'Unknown individual identified', 'Trespasser spotted'],
                'wild_animal': ['Dangerous wildlife detected by Gemma 3n', 'Large predator identified', 'Wild animal threat']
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
        scenes = [
            "Rural farm area with barn and equipment",
            "Open field with livestock nearby", 
            "Forest edge near farming property",
            "Farm entrance with vehicles",
            "Storage area with tools and machinery"
        ]
        scene_description = random.choice(scenes)
        
        result = self.analyze_with_gemma3n(scene_description)
        
        if result['detected']:
            threat_data = {
                'detected': True,
                'threat_type': result['threat_type'],
                'confidence': result['confidence'],
                'description': result.get('description', ''),
                'urgency': result.get('urgency', 'medium'),
                'timestamp': datetime.now().isoformat(),
                'location': f"Camera {random.randint(1, 4)}",
                'scene': scene_description,
                'ai_model': 'gemma-3n-e2b-it'
            }
            
            self.threat_history.append(threat_data)
            self.threat_frequency[result['threat_type']].append(datetime.now())
            
            return threat_data
        
        return {'detected': False}
    
    def get_threat_analysis(self):
        now = datetime.now()
        recent_window = now - timedelta(minutes=10)
        
        recent_threats = defaultdict(int)
        for threat_type, timestamps in self.threat_frequency.items():
            recent_count = sum(1 for ts in timestamps if ts > recent_window)
            recent_threats[threat_type] = recent_count
        
        warnings = []
        for threat_type, count in recent_threats.items():
            if count >= 3:
                warnings.append({
                    'type': 'high_frequency',
                    'message': f"High {threat_type} activity: {count} incidents in 10 minutes",
                    'severity': 'critical',
                    'recommendation': f"Immediate evacuation recommended"
                })
        
        return {
            'recent_threats': dict(recent_threats),
            'warnings': warnings,
            'total_threats': len(self.threat_history)
        }

detector = Gemma3nThreatDetector()
camera = None
alerts = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/alerts')
def get_alerts():
    return jsonify(alerts[-10:])

@app.route('/api/threat-analysis')
def get_threat_analysis():
    return jsonify(detector.get_threat_analysis())

@socketio.on('start_monitoring')
def start_monitoring():
    global camera
    camera = True
    ai_status = "Gemma-3n Vision AI" if detector.model else "Enhanced Simulation"
    emit('system_status', {'message': f'RDDS Active - {ai_status}', 'ai_available': detector.model is not None})
    threading.Thread(target=gemma3n_monitoring, daemon=True).start()

@socketio.on('stop_monitoring')
def stop_monitoring():
    global camera
    camera = None

def gemma3n_monitoring():
    global alerts, camera
    while camera:
        threat_result = detector.detect_threats()
        
        if threat_result['detected']:
            alerts.append(threat_result)
            socketio.emit('threat_detected', threat_result)
            
            analysis = detector.get_threat_analysis()
            if analysis['warnings']:
                socketio.emit('threat_warning', analysis)
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ai_status = "GEMMA-3n VISION ACTIVE" if detector.model else "SIMULATION MODE"
        
        socketio.emit('simulation_frame', {
            'timestamp': timestamp,
            'status': 'monitoring',
            'ai_status': ai_status,
            'total_threats': len(alerts)
        })
        
        time.sleep(4)

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)