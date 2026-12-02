# Multilingual BERT Named Entity Recognition (NER) App

This repository contains a simple web application powered by **Gradio** that leverages a fine-tuned multilingual BERT model to identify named entities (Persons, Organizations, and Locations) from input text.

The underlying model is loaded directly from Hugging Face Hub: [sajida12/bert-base-multilingual-cased-wikiann-ner](https://huggingface.co/sajida12/bert-base-multilingual-cased-wikiann-ner).

## Repository Structure
- `app.py`: The Gradio web application script.
- `requirements.txt`: Python package dependencies.
- `README.md`: Documentation for this application.

## How to Run locally

1. **Clone the repository:**
   ```bash
   git clone <YOUR_GITHUB_REPOSITORY_URL>
   cd <REPOSITORY_NAME>
   ```

2. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. Open the local address provided by Gradio in your browser (usually `http://127.0.0.1:7860`).