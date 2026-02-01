import os
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
from flask_cors import CORS
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)
CORS(app)
app.config["UPLOAD_FOLDER"] = "uploads"

client = OpenAI(api_key=API_KEY)

@app.route("/classify", methods=["POST"])
def classify_image():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    filename = secure_filename(file.filename)
    save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(save_path)

    # Read image bytes
    with open(save_path, "rb") as f:
        image_bytes = f.read()

    prompt = "Classify this waste image as recyclable or non-recyclable and give a short explanation."

    response = client.responses.create(
        model="gemini-v1.5",
        input=[{
            "role": "user",
            "content": [
                {"type": "input_text", "text": prompt},
                {"type": "input_image", "image": image_bytes}
            ]
        }],
        max_output_tokens=200
    )

    explanation = response.output_text.strip() if hasattr(response, "output_text") else "Could not classify."

    return jsonify({"result": explanation})

if __name__ == "__main__":
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    app.run(debug=True)
