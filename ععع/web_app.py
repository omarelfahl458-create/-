from flask import Flask, render_template_string, request, send_file
from templates import build_contract
from contract_generator import generate_pdf
import os

app = Flask(__name__)
os.makedirs("output", exist_ok=True)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Contract Generator</title>

<style>
body {
    font-family: Arial;
    background: linear-gradient(135deg,#0f172a,#1e293b);
    color: white;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}

.card {
    background: rgba(255,255,255,0.06);
    padding: 25px;
    border-radius: 15px;
    width: 320px;
    text-align:center;
}

input {
    width: 90%;
    padding: 10px;
    margin: 6px 0;
    border-radius: 8px;
    border: none;
}

button {
    width: 95%;
    padding: 12px;
    background: #22c55e;
    border: none;
    border-radius: 8px;
    color: white;
    cursor: pointer;
}
</style>
</head>

<body>

<div class="card">
    <h2>🧾 Contract Generator</h2>

    <form method="POST">
        <input name="client" placeholder="Client Name">
        <input name="provider" placeholder="Provider Name">
        <input name="service" placeholder="Service">
        <input name="price" placeholder="Price">
        <input name="duration" placeholder="Duration">

        <button type="submit">Generate Contract</button>
    </form>
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        client = request.form["client"]
        provider = request.form["provider"]
        service = request.form["service"]
        price = request.form["price"]
        duration = request.form["duration"]

        text = build_contract(client, provider, service, price, duration)

        file_path = f"output/contract_{client}.pdf"
        generate_pdf(text, file_path)

        return f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Success</title>

<style>
body {{
    margin:0;
    font-family: Arial;
    background: linear-gradient(135deg,#0f172a,#1e293b);
    color:white;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}}

.card {{
    background: rgba(255,255,255,0.06);
    padding: 40px;
    border-radius: 20px;
    text-align:center;
    animation: pop 0.5s ease;
}}

@keyframes pop {{
    from {{ transform: scale(0.7); opacity:0; }}
    to {{ transform: scale(1); opacity:1; }}
}}

h1 {{
    color:#22c55e;
}}

a {{
    display:inline-block;
    margin-top:20px;
    padding:12px 18px;
    background:#22c55e;
    color:white;
    text-decoration:none;
    border-radius:10px;
}}

a:hover {{
    background:#16a34a;
}}
</style>
</head>

<body>

<div class="card">
    <h1>✅ Contract Created Successfully</h1>
    <p>Your PDF is ready</p>

    <a href="/download/{client}">📥 Download Contract</a>
</div>

</body>
</html>
"""

    return render_template_string(HTML)

@app.route("/download/<name>")
def download(name):
    path = f"output/contract_{name}.pdf"
    return send_file(path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)