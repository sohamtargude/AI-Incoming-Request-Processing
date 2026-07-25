import os
import json
from dotenv import load_dotenv
from google import genai

# Load API Key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Create Gemini Client
client = genai.Client(api_key=api_key)


def classify_request(customer_request):

    prompt = f"""
You are an AI Customer Support Classifier.

Classify the customer request into one of these categories:
1. Complaint
2. General Enquiry
3. Service Request
4. Escalation / Urgent

Urgency can only be:
Low
Medium
High
Critical

Return ONLY valid JSON.

Format:
{{
    "request_type": "",
    "urgency": "",
    "reason": ""
}}

Customer Request:
{customer_request}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return json.loads(response.text)

if __name__ == "__main__":

    result = classify_request(
        "I have been charged twice."
    )

    print(result)