from flask import Flask, request, jsonify
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.route("/upload-debug", methods=["POST"])
def upload_debug():
    # Require multipart/form-data
    content_type = request.headers.get("Content-Type", "") or request.headers.get("content-type", "")
    if "multipart/form-data" not in content_type.lower():
        return jsonify({
            "message": "Content-Type must be multipart/form-data",
            "received": content_type,
        }), 400

    files = []
    for key in request.files.keys():
        files.extend(request.files.getlist(key))

    if not files:
        return jsonify({"message": "No files uploaded"}), 400

    result = []

    for f in files:
        name = f.filename or "unnamed"
        raw = f.read()             
        size_bytes = len(raw)
        magic = raw[:16]           

        logger.info(
            f"[DEBUG-UPLOAD] name={name}, size={size_bytes}, magic={magic!r}"
        )

        result.append({
            "name": name,
            "size_bytes": size_bytes,
            "magic_hex": magic.hex(),   
        })

    return jsonify({"files": result}), 200 


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, debug=True)
