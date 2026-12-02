
# BERT Named Entity Recognition Application

## 1. Project Overview

This project is a Named Entity Recognition (NER) application
developed using Python, Streamlit, and a fine-tuned
Multilingual BERT (mBERT) model.

The purpose of this project is to identify named entities
from user-provided text.

The application can identify:

- PER: Person names
- ORG: Organization names
- LOC: Location names

## 2. Example

Input:

Sajida studies at the University of Gwadar in Pakistan.

The application uses the trained BERT model to identify
entities in the sentence and displays the predicted entity
types and confidence scores.

The actual predictions depend on the trained model.

## 3. Technologies Used

- Python
- Streamlit
- Hugging Face Transformers
- PyTorch
- Multilingual BERT (mBERT)
- Hugging Face Hub
- Pandas

## 4. Project Structure

bert-ner-streamlit-app/

- app.py
- requirements.txt
- README.md
- .gitignore
- .streamlit/secrets.toml.example

## 5. Requirements

Before running the application, install:

- Python 3.10 or newer
- pip
- Internet connection
- A fine-tuned NER model uploaded to Hugging Face Hub

## 6. Installation

First, clone the GitHub repository:

git clone https://github.com/YOUR_USERNAME/bert-ner-streamlit-app.git

Move into the project directory:

cd bert-ner-streamlit-app

Create a virtual environment:

python -m venv venv

Activate the environment on Windows:

venv\Scripts\activate

Install the required libraries:

pip install -r requirements.txt

## 7. Configure Hugging Face Model

Create this file:

.streamlit/secrets.toml

Add your Hugging Face model repository ID:

HF_MODEL_ID = "YOUR_USERNAME/YOUR_MODEL_REPOSITORY"

For a private model, also add:

HF_TOKEN = "YOUR_HUGGING_FACE_READ_TOKEN"

For a public model, HF_TOKEN is not required.

Never upload your actual access token to GitHub.

## 8. Run the Application

Run the following command:

streamlit run app.py

The application will open in your browser.

Default local address:

http://localhost:8501

## 9. How the Application Works

1. The user enters text in the application.
2. The application loads the fine-tuned mBERT model.
3. The tokenizer converts the input text into model tokens.
4. The NER model predicts named entities.
5. The application displays entity names, types, and confidence scores.

## 10. Model Information

The application loads the fine-tuned model directly
from the Hugging Face Hub.

The model repository must contain:

- config.json
- Model weights (model.safetensors or pytorch_model.bin)
- Tokenizer files
- Label configuration

## 11. Project Purpose

This project demonstrates how a fine-tuned Transformer
model can be used in a real-world NLP application.

It provides a simple interface for testing Named Entity
Recognition without requiring users to write Python code.
