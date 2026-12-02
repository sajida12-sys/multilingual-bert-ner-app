# Multilingual BERT Named Entity Recognition (NER) App

This repository hosts a **Streamlit** web application utilizing our custom fine-tuned Multilingual BERT (mBERT) model for Named Entity Recognition.

The model is automatically downloaded from the Hugging Face Hub: [sajida12/bert-base-multilingual-cased-wikiann-ner](https://huggingface.co/sajida12/bert-base-multilingual-cased-wikiann-ner)

## Local Installation

1. Clone the repository:
   ```bash
   git clone <YOUR_GITHUB_REPOSITORY_URL>
   cd <REPOSITORY_NAME>
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Launch the Streamlit application:
   ```bash
   streamlit run app.py
   ```