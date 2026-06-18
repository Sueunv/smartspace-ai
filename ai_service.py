import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_office(images, prompt):

    contents = []

    contents.append(
        f"""
You are SmartSpace AI.

The user uploaded multiple office images.

User Query:
{prompt}

Your job is to answer the user's query by comparing ALL uploaded images.

Important Rules:

1. Understand what the user is asking.
2. Compare every uploaded image.
3. Select the single best image.
4. Explain WHY it is best.
5. Mention weaknesses of the other images.
6. Use the actual uploaded filename.
7. Do NOT invent image names.
8. Do NOT assume a fixed office-design analysis.
9. Adapt your answer to the user's question.

Return in this format:

🏆 BEST MATCH
<filename>

📊 SCORE
<x>/10

📝 REASONING
<why this image is the best answer to the user's query>

⚖️ COMPARISON
<compare against the other uploaded images>
"""
    )

    for image in images:

        filepath = os.path.join(
            "uploads",
            image["saved_name"]
        )

        extension = filepath.lower().split(".")[-1]

        mime_type = "image/jpeg"

        if extension == "png":
            mime_type = "image/png"

        contents.append(
            f"Filename: {image['name']}"
        )

        with open(filepath, "rb") as f:

            contents.append(
                types.Part.from_bytes(
                    data=f.read(),
                    mime_type=mime_type
                )
            )

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents
        )

        return {
            "analysis": response.text
        }

    except Exception as e:

        return {
            "analysis": f"AI service temporarily unavailable:\n\n{str(e)}"
        }
