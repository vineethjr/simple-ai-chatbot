import gradio as gr

def chatbot(message, history):
    
    message = message.lower()

    if "hello" in message:
        return "Hello! How can I help you today?"

    elif "your name" in message:
        return "I am VJR AI Bot."

    elif "python" in message:
        return "Python is a powerful programming language."

    elif "ai" in message:
        return "Artificial Intelligence is transforming the world."

    else:
        return "Sorry, I am still learning."


demo = gr.ChatInterface(fn=chatbot)

demo.launch()