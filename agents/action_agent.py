def extract_actions(transcript, llm):
    prompt = f"""
    You are a project manager. From the following transcript, extract key decisions and action items.

    TRANSCRIPT:
    {transcript}

    FORMATTING RULES FOR ACTION ITEMS:
    - Use EXACTLY this format: [Person Name] | [Task Description]
    - Example: Alisher | Set up the Api's and git
    - Example: Usman | Build the Frontend dashboard

    Return decisions first, then the header 'ACTIONS:' followed by the formatted list.
    """
    return llm.invoke(prompt).content