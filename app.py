from flask import Flask, render_template, jsonify
import threading
from sniffer import start_sniffing, stop_sniffing, packet_buffer
from analyzer import analyze

app = Flask(__name__)

sniffer_thread = None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/start")
def start():
    global sniffer_thread

    if sniffer_thread is None or not sniffer_thread.is_alive():
        sniffer_thread = threading.Thread(target=start_sniffing)
        sniffer_thread.daemon = True
        sniffer_thread.start()

    return jsonify({"status": "started"})

@app.route("/stop")
def stop():
    stop_sniffing()
    return jsonify({"status": "stopped"})

@app.route("/live")
def live():
    packets = list(packet_buffer)
    stats = analyze(packets)

    return jsonify({
        "packets": packets[-50:],  # last 50 packets
        "stats": stats
    })

if __name__ == "__main__":
    app.run(debug=True)