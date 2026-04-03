import os
from flask import Flask, jsonify, Response

app = Flask(__name__)

DAMAGED_SYSTEM = "engines"

SYSTEM_CODES = {
    "navigation": "NAV-01",
    "communications": "COM-02",
    "life_support": "LIFE-03",
    "engines": "ENG-04",
    "deflector_shield": "SHLD-05"
}
# Primera Llamada: GET /status

@app.route("/status", methods=["GET"])
def status():
    return jsonify({
        "damaged_system": DAMAGED_SYSTEM
    })

#Segunda Llamada: GET /repair-bay

@app.route("/repair-bay", methods=["GET"])
def repair_bay():
    code = SYSTEM_CODES[DAMAGED_SYSTEM]

    html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Repair</title>
</head>
<body>
    <div class="anchor-point">{code}</div>
</body>
</html>"""

    return Response(html, mimetype="text/html")

#Tercera Llamada: POST /teapot

@app.route("/teapot", methods=["POST"])
def teapot():
    return "I'm a teapot", 418

@app.route("/", methods=["GET"])
def home():
    return """
    <h1>Repair API Online</h1>
    <p>Endpoints disponibles:</p>
    <ul>
        <li>GET /status</li>
        <li>GET /repair-bay</li>
        <li>POST /teapot</li>
    </ul>
    """

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)