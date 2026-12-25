from flask import Flask, render_template, request, jsonify, session
from Game import new_state, run_command

app = Flask(__name__)
app.secret_key = "signal-break-dev-key"

@app.route("/")
def home():
    session.clear()
    return render_template("index.html")

@app.route("/command", methods=["POST"])
def handle_command():
    data = request.get_json()
    raw = data.get("command", "")
    state = session.get("state", new_state())

    reply, state = run_command(raw, state)
    session["state"] = new_state() if state["done"] else state

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)