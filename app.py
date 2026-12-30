import os
from flask import Flask, render_template_string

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

<h2>College Project – Consent Demo</h2>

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

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
