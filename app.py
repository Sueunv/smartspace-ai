from flask import Flask
from flask import render_template
from flask import request
from flask import send_from_directory

import os
import uuid

from ai_service import analyze_office

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


@app.route("/")
def index():

    return render_template(
        "index.html"
    )


@app.route(
    "/",
    methods=["POST"]
)
def analyze():

    images = request.files.getlist(
        "images"
    )

    query = request.form.get(
        "query"
    )

    uploaded_files = []

    for image in images:

        if image.filename == "":
            continue

        filename = (
            str(uuid.uuid4())[:8]
            + "_"
            + image.filename
        )

        filepath = os.path.join(
            UPLOAD_FOLDER,
            filename
        )

        image.save(filepath)

        uploaded_files.append(
            {
                "name": image.filename,
                "saved_name": filename
            }
        )

    ai_result = analyze_office(
        uploaded_files,
        query
    )

    return render_template(
        "index.html",
        uploaded_files=uploaded_files,
        result=ai_result["analysis"]
    )


@app.route(
    "/uploads/<filename>"
)
def uploaded_file(filename):

    return send_from_directory(
        UPLOAD_FOLDER,
        filename
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
