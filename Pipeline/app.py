import gradio as gr
from generate import generate

LATEX_DELIMITERS = [
    {"left": "$$", "right": "$$", "display": True},
    {"left": "$", "right": "$", "display": False},
]

MAX_QUESTIONS = 20

def init_state():
    return {"count": 0}

def rag_response(message, history, state):
    if state["count"] >= MAX_QUESTIONS:
        return "Limite de questions atteinte pour cette session. Veuillez recharger la page pour recommencer."
    state["count"] += 1
    return generate(message, history=history)

gr.ChatInterface(
    fn=rag_response,
    additional_inputs=[gr.State(init_state)],
    chatbot=gr.Chatbot(
        height=600,
        latex_delimiters=LATEX_DELIMITERS,
    ),
).launch()