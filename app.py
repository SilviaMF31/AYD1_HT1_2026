from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/api/favorito", methods=["GET"])
def favorito():
    return jsonify({
        "nombre": "Silvia María Mejía Fernández",
        "cancion": "Take Me to the Beach"
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
