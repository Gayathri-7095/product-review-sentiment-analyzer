template = """
Analyze the following product review.

Return ONLY valid JSON.

Format:
{{
    "sentiment": "Positive or Negative or Mixed",
    "sentiment_score": number,
    "key_points": ["point1", "point2"],
    "summary": "short summary"
}}

Rules:
1. Return ONLY JSON.
2. Do not include markdown.
3. Do not include explanations.
4. Do not include extra text before or after JSON.

Review:
{review}
"""