import gradio as gr
from transformers import pipeline
import torch

# Load the model directly from your Hugging Face repository
repo_id = "sajida12/bert-base-multilingual-cased-wikiann-ner"
ner_pipeline = pipeline(
    "token-classification",
    model=repo_id,
    tokenizer=repo_id,
    aggregation_strategy="simple",
    device=0 if torch.cuda.is_available() else -1,
)

def perform_ner(text):
    try:
        entities = ner_pipeline(text)
        highlighted_entities = []
        for entity in entities:
            highlighted_entities.append({
                "word": entity["word"],
                "entity": entity["entity_group"],
                "score": round(float(entity["score"]), 4)
            })
        return highlighted_entities
    except Exception as e:
        return f"Error: {str(e)}"

demo = gr.Interface(
    fn=perform_ner,
    inputs=gr.Textbox(lines=3, placeholder="Enter text to detect entities..."),
    outputs=gr.JSON(label="Detected Named Entities"),
    title="Multilingual BERT NER App",
    description=f"Enter a sentence in any language to extract Location (LOC), Organization (ORG), and Person (PER) entities using the model loaded from: {repo_id}",
    examples=[
        ["Sajida studies at the University of Gwadar in Pakistan."],
        ["United Nations officials visited Tokyo to discuss global initiatives."]
    ]
)

if __name__ == "__main__":
    demo.launch()