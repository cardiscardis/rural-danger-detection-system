from flask import Flask, render_template_string, jsonify
from flask_socketio import SocketIO, emit
import random
import time
import threading
from datetime import datetime, timedelta
import json
from collections import defaultdict, deque

app = Flask(__name__)
app.config['SECRET_KEY'] = 'rdds-cloud-key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Cloud-optimized threat detector (no heavy dependencies)
class CloudThreatDetector:
    def __init__(self):
        self.threat_history = deque(maxlen=50)
        self.threat_frequency = defaultdict(list)
        
    def detect_threats(self):
        if random.random() < 0.15:
            threats = ['weapon', 'intruder', 'wild_animal']
            threat_type = random.choice(threats)
            confidence = random.uniform(0.75, 0.95)
            urgency = 'high' if confidence > 0.9 else ('medium' if confidence > 0.8 else 'low')
            
            descriptions = {
                'weapon': ['Armed individual detected in farm area', 'Dangerous weapon spotted', 'Firearm identified near workers'],
                'intruder': ['Unauthorized person in restricted zone', 'Unknown individual detected', 'Trespasser near equipment'],
                'wild_animal': ['Large predator approaching farm', 'Dangerous wildlife detected', 'Wild animal near livestock']
            }
            
            threat_data = {
                'detected': True,
                'threat_type': threat_type,
                'confidence': confidence,
                'description': random.choice(descriptions[threat_type]),
                'urgency': urgency,
                'timestamp': datetime.now().isoformat(),
                'location': f"Camera {random.randint(1, 4)}",
                'scene': f"Rural farm sector {random.randint(1, 6)}"
            }
            
            self.threat_history.append(threat_data)
            self.threat_frequency[threat_type].append(datetime.now())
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
                    'message': f"Critical: {count} {threat_type} incidents in 10 minutes",
                    'severity': 'critical'
                })
        
        return {
            'recent_threats': dict(recent_threats),
            'warnings': warnings,
            'total_threats': len(self.threat_history)
        }

detector = CloudThreatDetector()
camera = None
alerts = []

# Embedded HTML for cloud deployment
CLOUD_HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>RDDS Cloud Demo</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: Arial, sans-serif; background: #1a1a1a; color: white; }
        .header { background: #2c3e50; padding: 1rem; text-align: center; }
        .cloud-badge { background: #3498db; color: white; padding: 0.25rem 0.5rem; border-radius: 12px; font-size: 0.8rem; }
        .container { display: grid; grid-template-columns: 1fr; gap: 1rem; padding: 1rem; }
        @media (min-width: 768px) { .container { grid-template-columns: 2fr 1fr; } }
        .section { background: #2c2c2c; border-radius: 8px; padding: 1rem; }
        .btn { padding: 0.5rem 1rem; margin: 0.25rem; border: none; border-radius: 4px; cursor: pointer; }
        .btn-start { background: #27ae60; color: white; }
        .btn-stop { background: #e74c3c; color: white; }
        .status { padding: 0.5rem; margin: 0.5rem 0; border-radius: 4px; }
        .status.active { background: #27ae60; }
        .status.inactive { background: #7f8c8d; }
        #canvas { width: 100%; max-width: 640px; border: 2px solid #555; }
        .alert-item { background: #e74c3c; padding: 0.5rem; margin: 0.5rem 0; border-radius: 4px; }
        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: 1rem; margin: 1rem 0; }
        .stat-card { background: #34495e; padding: 1rem; border-radius: 4px; text-align: center; }
    </style>
</head>
<body>
    <div class="header">
        <h1>🛡️ RDDS Cloud Demo <span class="cloud-badge">☁️ CLOUD</span></h1>
        <p>Location-Independent AI Safety Monitoring</p>
    </div>
    
    <div class="container">
        <div class="section">
            <button class="btn btn-start" onclick="startMonitoring()">🎥 Start Monitoring</button>
            <button class="btn btn-stop" onclick="stopMonitoring()">⏹️ Stop</button>
            
            <div class="status inactive" id="status">📡 System Status: Ready</div>
            
            <canvas id="canvas" width="640" height="480"></canvas>
            
            <div class="stats">
                <div class="stat-card"><h3 id="threatCount">0</h3><p>Threats</p></div>
                <div class="stat-card"><h3 id="uptime">00:00:00</h3><p>Uptime</p></div>
                <div class="stat-card"><h3 id="location">CLOUD</h3><p>Deployment</p></div>
            </div>
        </div>
        
        <div class="section">
            <h2>🚨 Live Alerts</h2>
            <div id="alertsList">Ready for cloud monitoring...</div>
        </div>
    </div>
    
    <script>
        const socket = io();
        let monitoring = false;
        let startTime = null;
        let threatCount = 0;
        
        socket.on('threat_detected', function(data) {
            threatCount++;
            document.getElementById('threatCount').textContent = threatCount;
            addAlert(data);
            document.body.style.background = '#8b0000';
            setTimeout(() => document.body.style.background = '#1a1a1a', 500);
        });
        
        socket.on('simulation_frame', function(data) {
            const canvas = document.getElementById('canvas');
            const ctx = canvas.getContext('2d');
            
            ctx.fillStyle = '#1a1a1a';
            ctx.fillRect(0, 0, 640, 480);
            
            // Grid
            ctx.strokeStyle = '#333';
            for(let i = 0; i < 640; i += 40) {
                ctx.beginPath(); ctx.moveTo(i, 0); ctx.lineTo(i, 480); ctx.stroke();
            }
            
            ctx.fillStyle = '#3498db';
            ctx.font = 'bold 24px Arial';
            ctx.fillText('☁️ CLOUD DEPLOYMENT', 150, 150);
            
            ctx.fillStyle = '#ecf0f1';
            ctx.font = '18px Arial';
            ctx.fillText('Location-Independent Monitoring', 160, 180);
            
            ctx.font = '14px Arial';
            ctx.fillText('🕐 ' + data.timestamp, 220, 220);
            
            const pulse = Math.sin(Date.now() / 400) * 0.5 + 0.5;
            ctx.fillStyle = `rgba(52, 152, 219, ${pulse})`;
            ctx.beginPath();
            ctx.arc(320, 280, 20, 0, 2 * Math.PI);
            ctx.fill();
        });
        
        function startMonitoring() {
            if (!monitoring) {
                socket.emit('start_monitoring');
                monitoring = true;
                startTime = Date.now();
                document.getElementById('status').className = 'status active';
                document.getElementById('status').textContent = '📡 Cloud Monitoring Active';
                document.getElementById('alertsList').innerHTML = '';
                setInterval(updateUptime, 1000);
            }
        }
        
        function stopMonitoring() {
            socket.emit('stop_monitoring');
            monitoring = false;
            document.getElementById('status').className = 'status inactive';
            document.getElementById('status').textContent = '📡 System Stopped';
        }
        
        function addAlert(data) {
            const list = document.getElementById('alertsList');
            const div = document.createElement('div');
            div.className = 'alert-item';
            div.innerHTML = `<strong>${data.threat_type.toUpperCase()}</strong><br>
                ${data.description}<br>
                <small>Confidence: ${(data.confidence * 100).toFixed(1)}% | ${data.urgency}</small>`;
            list.insertBefore(div, list.firstChild);
        }
        
        function updateUptime() {
            if (monitoring && startTime) {
                const elapsed = Date.now() - startTime;
                const hours = Math.floor(elapsed / 3600000);
                const minutes = Math.floor((elapsed % 3600000) / 60000);
                const seconds = Math.floor((elapsed % 60000) / 1000);
                document.getElementById('uptime').textContent = 
                    `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
            }
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(CLOUD_HTML)

@app.route('/api/alerts')
def get_alerts():
    return jsonify(alerts[-10:])

@socketio.on('start_monitoring')
def start_monitoring():
    global camera
    camera = True
    emit('system_status', {'message': 'Cloud RDDS Active'})
    threading.Thread(target=cloud_monitoring, daemon=True).start()

@socketio.on('stop_monitoring')
def stop_monitoring():
    global camera
    camera = None

def cloud_monitoring():
    global alerts, camera
    while camera:
        threat_result = detector.detect_threats()
        
        if threat_result['detected']:
            alerts.append(threat_result)
            socketio.emit('threat_detected', threat_result)
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        socketio.emit('simulation_frame', {
            'timestamp': timestamp,
            'status': 'monitoring'
        })
        
        time.sleep(3)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, debug=False)