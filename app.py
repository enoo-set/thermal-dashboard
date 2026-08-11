from flask import Flask, jsonify, render_template
import psutil

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/stats')
def api_stats():
    cpu = psutil.cpu_percent(interval=0.5, percpu=False)
    ram = psutil.virtual_memory().percent
    temps = {}
    try:
        sensors = psutil.sensors_temperatures()
        if isinstance(sensors, dict):
            for name, entries in sensors.items():
                if entries:
                    temps[name] = [entry.current for entry in entries if hasattr(entry, 'current')]
    except Exception:
        temps = {}

    return jsonify({'cpu': cpu, 'ram': ram, 'temps': temps})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
