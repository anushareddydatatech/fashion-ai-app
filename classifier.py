import os
import base64
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def image_to_base64(image_path):
    with open(image_path, "rb") as file:
        return base64.b64encode(file.read()).decode("utf-8")


def classify_image(image_path):
    image_base64 = image_to_base64(image_path)

    prompt = """
    You are a fashion assistant.

    Analyze this garment image and return only valid JSON.

    Fields:
    - description
    - garment_type
    - style
    - material
    - color_palette
    - pattern
    - season
    - occasion
    - consumer_profile
    - trend_notes
    - location_context

    Keep values short and practical.
    If unsure, use "unknown".
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        },
                    },
                ],
            }
        ],
        temperature=0.2,
    )

    text = response.choices[0].message.content
    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)