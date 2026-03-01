import os
import json
from google import genai # New SDK
from dotenv import load_dotenv

load_dotenv()

# Initialize the modern Gemini Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_financial_insights(transactions_data):
    if not transactions_data:
        return {
            "summary": "No transactions available yet.",
            "overspending": "Not enough data.",
            "recommendations": ["Add transactions to receive AI insights."]
        }

    # Configuration to ensure the model returns clean JSON without backticks
    config = {
        "response_mime_type": "application/json"
    }

    prompt = f"""
    You are an AI financial advisor. Analyze the transactions and return a JSON object.
    
    Required keys:
    "summary": "short financial analysis",
    "overspending": "which category overspends",
    "recommendations": ["tip1", "tip2", "tip3"]

    Transactions Data:
    {transactions_data}
    """

    try:
        # Using gemini-2.5-flash as identified in your list_models.py output
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=prompt,
            config=config
        )

        # Parse the JSON directly from the response text
        data = json.loads(response.text)

        return {
            "summary": data.get("summary", "Analysis unavailable."),
            "overspending": data.get("overspending", "No specific category identified."),
            "recommendations": data.get("recommendations", []),
        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        print("GEMINI ERROR >>>", e)

        return {
            "summary": f"GEMINI ERROR: {str(e)}",
            "overspending": "Error occurred",
            "recommendations": []
        }