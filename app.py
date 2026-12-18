from flask import Flask, jsonify, request, render_template
from urllib.parse import urlsplit

app = Flask(__name__)
MAX_BIO_LENGTH = 300

@app.route("/")
def home():
    return render_template("index.html", max_bio_length=MAX_BIO_LENGTH)

@app.route("/profile", methods=["POST"])
def create_profile():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Please submit profile details as JSON."}), 400

    name, bio, image_url = data.get("name"), data.get("bio"), data.get("image_url")
    errors = {}
    if not isinstance(name, str) or not name.strip():
        errors["name"] = "Please enter your name."
    if not isinstance(bio, str) or not bio.strip():
        errors["bio"] = "Please enter a short bio."
    elif len(bio) > MAX_BIO_LENGTH:
        errors["bio"] = f"Bio must be {MAX_BIO_LENGTH} characters or fewer."
    if not isinstance(image_url, str) or not image_url.strip():
        errors["image_url"] = "Please enter an image URL."
    elif not image_url.startswith("https://") or not urlsplit(image_url).netloc:
        errors["image_url"] = "Please enter a valid image URL starting with https://."

    if errors:
        return jsonify({"error": "Please correct the highlighted fields.", "fields": errors}), 400

    return jsonify({"message": "Profile created successfully.",
                    "profile": {"name": name.strip(), "bio": bio.strip(),
                                "image_url": image_url.strip()}}), 201

if __name__ == "__main__":
    app.run(debug=True)
