from flask import Flask, request, jsonify
from datetime import datetime
 
app = Flask(__name__)
 
@app.route("/", methods=["GET"])
def get_time():
    # Get client IP (handles reverse proxies / load balancers)
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    if ip:
        ip = ip.split(",")[0].strip()
 
    response = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "ip": ip
    }
    return jsonify(response), 200
 
if __name__ == "__main__":
    # Bind to all interfaces for Docker/K8s
    app.run(host="0.0.0.0", port=8080)