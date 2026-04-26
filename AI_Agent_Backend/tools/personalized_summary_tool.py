import os
from dotenv import load_dotenv
# from google import genai
import ollama

# ==========================
# LOAD ENV VARIABLES
# ==========================

load_dotenv()

# ==========================
# GEMINI CLIENT
# ==========================

# client = genai.Client(
#     api_key=os.getenv("GOOGLE_API_KEY")
# )

class PersonalizedSummaryTool:
    def __init__(self):
        self.model = os.getenv("OLLAMA_MODEL", "qwen2.5:0.5b")
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.client = ollama.Client(host=self.base_url)

    def generate(self, title, overview, user_query):
        prompt = f"""
User request:
{user_query}

Movie Title:
{title}

Movie Overview:
{overview}

Rewrite this overview into a short personalized summary.

Rules:
- 1 to 2 sentences only
- conversational tone
- mention why this fits the user's mood
- keep concise
- avoid spoilers
"""

        # response = client.models.generate_content(
        #     model="gemini-2.5-flash",
        #     contents=prompt
        # )
        
        response = self.client.chat(model=self.model, messages=[
            {'role': 'user', 'content': prompt}
        ])

        return response['message']['content'].strip()

_tool_instance = PersonalizedSummaryTool()

# ==========================
# PERSONALIZED SUMMARY
# ==========================

def generate_personalized_summary(
    title,
    overview,
    user_query
):
    return _tool_instance.generate(title, overview, user_query)