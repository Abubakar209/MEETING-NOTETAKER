from langchain_google_genai import ChatGoogleGenerativeAI
from config import GEMINI_API_KEY

llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="gemini-2.5-flash"
)

def summarize_meeting(transcript):
    prompt = f"""
    Summarize the following meeting transcript.
    Focus on key points and overall discussion:

    {transcript}
    """
    return llm.invoke(prompt).content
