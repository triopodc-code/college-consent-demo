import os
from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>College Consent Demo</title>
<style>
body {
  background:#101827;
  color:white;
  font-family:Arial;
  padding:20px;
}
.card {
  background:#1e293b;
  padding:16px;
  margin:12px 0;
  border-radius:12px;
}
button {
  background:#2563eb;
  color:white;
  border:0;
  padding:12px;
  margin:5px;
  border-radius:8px;
}
iframe {
  width:100%;
  aspect-ratio:16/9;
  border:0;
}
</style>
</head>
<body>

<h2>LIVE PROJECT MONITOR</h2>
<div class="card" id="serverStatus">Server: CHECKING...</div>
<div class="card" id="websiteStatus">Website: CHECKING...</div>
<div class="card" id="lastChecked">Last checked: Waiting...</div>
<script>
async function checkServer() {
  document.getElementById("lastChecked").innerText =
    "Last checked: " + new Date().toLocaleTimeString() + " | Auto refresh: ON (5 sec)";
  try {
    const r = await fetch("/health", {cache:"no-store"});
    const d = await r.json();
    document.getElementById("serverStatus").innerText =
      "Server: " + (r.ok ? d.status : "OFFLINE");
    document.getElementById("websiteStatus").innerText =
      "Website: " + (r.ok ? "WORKING" : "ERROR");
  } catch(e) {
    document.getElementById("serverStatus").innerText = "Server: OFFLINE";
    document.getElementById("websiteStatus").innerText = "Website: ERROR";
  }
}
checkServer();
setInterval(checkServer, 5000);
</script>
<h2>Permission Tests</h2>

<div class="card">
This demo tests browser camera and location permissions.
Your choice is visible. No photos or coordinates are uploaded.
</div>

<div class="card" id="cameraStatus">Camera: Not tested</div>
<button onclick="testCamera()">Test Camera Permission</button>

<div class="card" id="locationStatus">Location: Not tested</div>
<button onclick="testLocation()">Test Location Permission</button>

<div class="card">
<h3>Video</h3>
<iframe
src="https://www.youtube.com/embed/enQuoRciccM"
title="YouTube video"
allowfullscreen>
</iframe>
</div>

<script>
async function testCamera() {
  const status = document.getElementById("cameraStatus");
  try {
    const stream = await navigator.mediaDevices.getUserMedia({
      video: true,
      audio: false
    });
    status.innerText = "Camera: Permission granted";
    stream.getTracks().forEach(track => track.stop());
  } catch (error) {
    status.innerText = "Camera: Permission denied or unavailable";
  }
}

function testLocation() {
  const status = document.getElementById("locationStatus");

  if (!navigator.geolocation) {
    status.innerText = "Location: Not supported";
    return;
  }

  status.innerText = "Location: Waiting for permission";

  navigator.geolocation.getCurrentPosition(
    () => {
      status.innerText = "Location: Permission granted";
    },
    () => {
      status.innerText = "Location: Denied or unavailable"
    }
  );
}
</script>

</body>
</html>
"""

@app.route("/health")
def health():
    return jsonify(status="ONLINE"), 200

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
