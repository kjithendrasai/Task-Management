import google.generativeai as genai
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")

def analyze_tasks(tasks):
    prompt = f"""
    You are a task monitoring assistant.
    Tasks: {tasks}

    Give your answer in exactly this format:

    Pending: <count> tasks → <task1>, <task2>, <task3>, ...
    Do First: <top 3 tasks>
    Message: <very short advice in one sentence>
    """

    response = model.generate_content(prompt)
    return response.text


