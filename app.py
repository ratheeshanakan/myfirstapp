from flask import Flask, render_template_string, abort

app = Flask(__name__)

# AWS name -> Azure name, plus a one-line explanation
SERVICES = [
    ("Compute", "EC2", "Virtual Machines", "Rent virtual servers by the hour."),
    ("Storage", "S3", "Blob Storage", "Store files and objects at any scale."),
    ("Database", "RDS", "Azure SQL Database", "Managed relational databases."),
    ("Serverless", "Lambda", "Azure Functions", "Run code without managing servers."),
    ("Containers", "EKS", "AKS", "Managed Kubernetes clusters."),
    ("Identity", "IAM", "Entra ID", "Control who can access what."),
]

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Edwhere Learning | Cloud Basics</title>
<style>
:root{--brand:#1b3a8a;--accent:#f5a623;--bg:#f6f8fc;--ink:#1d2433}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,sans-serif;background:var(--bg);color:var(--ink)}
header{background:var(--brand);color:#fff;padding:1rem 1.5rem;display:flex;align-items:center;gap:.6rem}
header b{font-size:1.4rem}header b span{color:var(--accent)}
header small{opacity:.8}
main{max-width:860px;margin:auto;padding:1.5rem 1rem}
.hero{background:#fff;border-left:6px solid var(--accent);padding:1.2rem;border-radius:8px}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden;margin-top:1rem}
th{background:var(--brand);color:#fff;text-align:left}
th,td{padding:.7rem}tr:nth-child(even) td{background:#eef2fb}
a{color:var(--brand);font-weight:600}
footer{text-align:center;padding:1.5rem;opacity:.7;font-size:.9rem}
</style></head><body>
<header><b>Edw<span>here</span></b><small>Learning</small></header>
<main>
{% if item %}
  <p><a href="/">&larr; Back</a></p>
  <div class="hero"><h2>{{ item[0] }}</h2>
  <p><b>AWS:</b> {{ item[1] }}<br><b>Azure:</b> {{ item[2] }}</p>
  <p>{{ item[3] }}</p></div>
{% else %}
  <div class="hero"><h1>AWS vs Azure: Cloud Basics</h1>
  <p>A quick cheat sheet of equivalent services. Click a category to learn more.</p></div>
  <table><tr><th>Category</th><th>AWS</th><th>Azure</th></tr>
  {% for s in services %}
  <tr><td><a href="/service/{{ loop.index0 }}">{{ s[0] }}</a></td><td>{{ s[1] }}</td><td>{{ s[2] }}</td></tr>
  {% endfor %}</table>
{% endif %}
</main>
<footer>&copy; Edwhere Learning</footer>
</body></html>"""


@app.route("/")
def home():
    return render_template_string(PAGE, services=SERVICES, item=None)


@app.route("/service/<int:i>")
def service(i):
    if not 0 <= i < len(SERVICES):
        abort(404)
    return render_template_string(PAGE, services=SERVICES, item=SERVICES[i])


if __name__ == "__main__":
    app.run(debug=True)
