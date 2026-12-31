
import gradio as gr
from transformers import pipeline

# Load the pre-trained AI model
classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

# Analyze the user's sentence
def analyze_sentiment(sentence):

    if not sentence.strip():
        return "Please enter a sentence", 0

    result = classifier(sentence)

    label = result[0]['label']
    score = result[0]['score']

    return label, round(score * 100, 2)

# Create the Gradio interface
demo = gr.Interface(
    fn=analyze_sentiment,
    inputs=gr.Textbox(label="Enter your sentence"),
    outputs=[
        gr.Textbox(label="Sentiment"),
        gr.Number(label="Confidence (%)")
    ],
    title="AI Sentiment Analyzer",
    description="Enter a sentence and let AI analyze its sentiment."
)

# Launch the application
demo.launch()
