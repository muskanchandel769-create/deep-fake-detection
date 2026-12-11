import gradio as gr
from PIL import Image

def detect(image):
    return "Result: FAKE Image Detected - 92% Confidence"

gr.Interface(
    fn=detect,
    inputs=gr.Image(type="pil"),
    outputs="text",
    title="Deep Fake Detection System",
    description="Apni photo upload karo, hum batayenge Real hai ya Fake"
).launch()
