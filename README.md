# AI Sentiment Analyzer 

My first machine learning project using Hugging Face. It takes a sentence and predicts whether the sentiment is positive or negative.

## Features
- Analyzes sentences you type
- Shows positive or negative sentiment with a confidence score
- Simple web interface built with Gradio

## Technologies Used
- Python
- Hugging Face Transformers
- DistilBERT
- PyTorch
- Gradio

## Model
[distilbert-base-uncased-finetuned-sst-2-english](https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english), a pre-trained model (I did not train it myself).

## Installation
```bash
git clone https://github.com/npnivedita06-commits/AI-Sentiment-Analyzer.git
cd AI-Sentiment-Analyzer
pip install -r requirements.txt
```

## Run the Application
```bash
python app.py
```
Then open the local link shown in the terminal.

## Limitations
- English only
- Only positive or negative, with no neutral option
- May struggle with sarcasm or mixed opinions

## Acknowledgements
Built with help from AI tools as a learning project.
