import os
import uuid

from flask import Flask
from flask import render_template
from flask import request

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():

    uploaded_files = []
    result = None

    if request.method == "POST":

        images = request.files.getlist("images")

        if len(images) > 5:
            result = "Maximum 5 images allowed."

        else:

            for image in images:

                if image.filename == "":
                    continue

                unique_name = (
                    str(uuid.uuid4())[:8]
                    + "_"
                    + image.filename
                )

                filepath = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    unique_name
                )

                image.save(filepath)

                size_kb = round(
                    os.path.getsize(filepath) / 1024,
                    2
                )

                uploaded_files.append({
                    "name": image.filename,
                    "saved_name": unique_name,
                    "size": size_kb
                })

            result = (
                f"{len(uploaded_files)} image(s) uploaded successfully. "
                "Bedrock integration coming next."
            )

    return render_template(
        "index.html",
        uploaded_files=uploaded_files,
        result=result
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
