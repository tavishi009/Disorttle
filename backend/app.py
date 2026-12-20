from flask import Flask, jsonify, send_from_directory, session, request
import secrets
from game import generate_level, check
from flask_cors import CORS

app = Flask(__name__, static_folder="../frontend", static_url_path="/")
app.secret_key = secrets.token_hex(16) 
CORS(app, supports_credentials=True, origins=["null"])

@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/generate_level/<int:level_num>")
def get_level(level_num):
    secret, player = generate_level(level_num)
    session["secret"] = secret          # store secret server-side, tied to this session
    return jsonify({"player": player})  # only send player to frontend, NOT secret


@app.route("/check", methods=["POST"])
def check_positions():
    data = request.get_json()
    player = data["player"]
    secret = session.get("secret")

    if secret is None:
        return jsonify({"error": "No active level. Generate a level first."}), 400

    count = check(player, secret)
    total = len(secret)

    return jsonify({"count": count, "total": total, "won": count == total})


if __name__ == "__main__":
    app.run(debug=True)