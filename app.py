import os
from flask import Flask, request, render_template_string

app = Flask(__name__)

# 🔐 Store flag (hidden, not in UI)
app.config['FLAG'] = {
    "invoice_flag": "nexus{ssti_invoice_pro_04}"
}

@app.route("/")
def home():
    name = request.args.get("name", "")

    # 🔥 Professional UI + SSTI vulnerable
    template = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <title>ZYR Invoice System</title>

    <style>
    body {{
        margin: 0;
        font-family: 'Segoe UI';
        background: linear-gradient(135deg,#0f172a,#1e293b);
        color: white;
    }}

    .navbar {{
        background:#020617;
        padding:15px 30px;
        display:flex;
        justify-content:space-between;
    }}

    .container {{
        display:flex;
        justify-content:center;
        align-items:center;
        height:85vh;
    }}

    .card {{
        background:#020617;
        padding:30px;
        border-radius:16px;
        width:420px;
        box-shadow:0 10px 40px rgba(0,0,0,0.6);
    }}

    input {{
        width:100%;
        padding:12px;
        margin-top:10px;
        border-radius:8px;
        border:1px solid #334155;
        background:#020617;
        color:white;
    }}

    button {{
        width:100%;
        padding:12px;
        margin-top:15px;
        background:#2563eb;
        border:none;
        border-radius:8px;
        color:white;
        font-weight:bold;
    }}

    .result {{
        margin-top:20px;
        padding:15px;
        background:#0f172a;
        border-radius:10px;
    }}
    </style>
    </head>

    <body>

    <div class="navbar">
        <h2>🧾 ZYR Invoice</h2>
        <span>Business Tool</span>
    </div>

    <div class="container">

        <div class="card">

            <h3>Create Invoice</h3>

            <form>
                <input name="name" placeholder="Customer name...">
                <button>Generate</button>
            </form>

            <div class="result">
                <strong>Invoice for:</strong>
                <p>{name}</p>
            </div>

        </div>

    </div>

    </body>
    </html>
    """

    return render_template_string(template)


if __name__ == "__main__":
    app.run(debug=True)
