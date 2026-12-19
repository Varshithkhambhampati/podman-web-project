from flask import Flask, render_template_string
from datetime import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CI/CD Pipeline Dashboard</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
    body { background: #0f172a; color: #f1f5f9; min-height: 100vh; display: flex; justify-content: center; align-items: center; padding: 24px; }
    .card { background: #1e293b; border: 1px solid #334155; border-radius: 16px; max-width: 760px; width: 100%; padding: 32px; box-shadow: 0 20px 40px rgba(0,0,0,0.4); }
    .header { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; margin-bottom: 24px; }
    h1 { font-size: 1.6rem; color: #f8fafc; }
    .badge { background: #065f46; color: #6ee7b7; padding: 6px 14px; border-radius: 999px; font-size: 0.85rem; font-weight: 600; }
    .subtitle { color: #94a3b8; font-size: 0.95rem; margin-bottom: 24px; }
    .pipeline { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; margin-bottom: 24px; }
    .stage { background: #0f172a; border: 1px solid #334155; border-left: 4px solid #10b981; border-radius: 10px; padding: 14px; }
    .stage .name { font-weight: 600; font-size: 0.95rem; margin-bottom: 4px; }
    .stage .status { color: #34d399; font-size: 0.8rem; }
    .info { background: #0f172a; border-radius: 10px; padding: 16px; font-size: 0.9rem; line-height: 1.8; color: #cbd5e1; }
    .info strong { color: #f8fafc; }
  </style>
</head>
<body>
  <div class="card">
    <div class="header">
      <h1>CI/CD Pipeline Dashboard</h1>
      <span class="badge">● Build Passing</span>
    </div>
    <p class="subtitle">Automated build, containerization, and deployment powered by GitHub, Jenkins, and Podman.</p>

    <div class="pipeline">
      <div class="stage">
        <div class="name">1. Checkout</div>
        <div class="status">✓ GitHub Pulled</div>
      </div>
      <div class="stage">
        <div class="name">2. Build</div>
        <div class="status">✓ Syntax Verified</div>
      </div>
      <div class="stage">
        <div class="name">3. Containerize</div>
        <div class="status">✓ Podman Image</div>
      </div>
      <div class="stage">
        <div class="name">4. Deploy</div>
        <div class="status">✓ Live on :5000</div>
      </div>
    </div>

    <div class="info">
      <div><strong>Project:</strong> podman-web-project</div>
      <div><strong>Repository:</strong> github.com/Varshithkhambhampati/podman-web-project</div>
      <div><strong>Jenkins Job:</strong> Flask-CI-CD-Pipeline</div>
      <div><strong>Server Time:</strong> {{ now }}</div>
    </div>
  </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, now=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
