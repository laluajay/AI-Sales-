def get_response(user_input):
    """
    Stub for an AI knowledge base response.
    In a real app, this would call OpenAI or another LLM.
    """
    user_input = user_input.lower()
    if 'python' in user_input:
        return "Our Python Masterclass is a 12-week intensive program covering everything from basics to advanced web frameworks."
    elif 'web' in user_input:
        return "The Web Development Bootcamp teaches you HTML, CSS, JavaScript, React, and Node.js."
    elif 'ai' in user_input:
        return "The AI and Machine Learning course dives deep into neural networks, PyTorch, and deploying AI models."
    else:
        return "We offer courses in Python, Web Development, and AI. Which one would you like to hear more about?"
