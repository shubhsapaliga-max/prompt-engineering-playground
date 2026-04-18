from google import genai
import os 

client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_response(prompt, temperature):

    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
        config={
            "temperature": temperature
        }
    )

    return response.text