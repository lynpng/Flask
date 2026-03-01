from flask import Flask, send_from_directory, jsonify, request, abort
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

FILES_DIR = "files"
ALLOWED_EXTENSIONS = {".txt", ".pdf", ".png", ".jpg", ".jpeg", ".gif"}

# Exercício 1 - Servir index.html
@app.route("/")
def home():
    return send_from_directory("static", "index.html")

# Função auxiliar
def allowed_file(filename):
    _, ext = os.path.splitext(filename)
    return ext.lower() in ALLOWED_EXTENSIONS

def safe_path(filename):
    filename = secure_filename(filename)
    full_path = os.path.join(FILES_DIR, filename)
    if not os.path.abspath(full_path).startswith(os.path.abspath(FILES_DIR)):
        abort(403)
    return filename

# Exercício 2 - Listar arquivos
@app.route("/api/list")
def list_files():
    files = []
    for file in os.listdir(FILES_DIR):
        path = os.path.join(FILES_DIR, file)
        if os.path.isfile(path) and allowed_file(file):
            size = os.path.getsize(path)
            _, ext = os.path.splitext(file)
            files.append({
                "name": file,
                "size": size,
                "extension": ext
            })
    return jsonify(files)

# Exercício 3 - Abrir arquivo via GET
@app.route("/api/file/<path:filename>")
def get_file(filename):
    if not allowed_file(filename):
        abort(403)
    filename = safe_path(filename)
    return send_from_directory(FILES_DIR, filename)

# Exercício 4 - Abrir via POST
@app.route("/api/open", methods=["POST"])
def open_file():
    data = request.get_json()
    filename = data.get("filename")
    if not filename or not allowed_file(filename):
        abort(400)
    filename = safe_path(filename)
    return send_from_directory(FILES_DIR, filename)

if __name__ == "__main__":
    app.run(debug=True)
    