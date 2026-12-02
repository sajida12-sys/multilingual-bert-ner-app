import os
import streamlit as st
import pandas as pd
from transformers import pipeline
import torch

st.set_page_config(
    page_title="BERT NER Application",
    page_icon="🔎",
    layout="centered"
)

st.title("BERT Named Entity Recognition")
st.write(
    "Enter a sentence to identify people, organizations, and locations using our fine-tuned mBERT model."
)

MODEL_ID = "sajida12/bert-base-multilingual-cased-wikiann-ner"

@st.cache_resource
def load_model(model_id):
    return pipeline(
        "token-classification",
        model=model_id,
        tokenizer=model_id,
        aggregation_strategy="simple",
        device=0 if torch.cuda.is_available() else -1
    )

try:
    with st.spinner("Loading BERT model..."):
        ner = load_model(MODEL_ID)
except Exception as error:
    st.error("Unable to load the Hugging Face model.")
    st.code(str(error))
    st.stop()

user_text = st.text_area(
    "Enter your sentence:",
    value="Elon Musk founded SpaceX and Tesla in the United States",
    height=120
)

if st.button("Identify Named Entities", type="primary"):
    if not user_text.strip():
        st.warning("Please enter some text.")
    else:
        with st.spinner("Analyzing text..."):
            predictions = ner(user_text.strip())
        
        if predictions:
            results = []
            for item in predictions:
                results.append({
                    "Entity": item["word"],
                    "Entity Type": item.get("entity_group", item.get("entity", "Unknown")),
                    "Confidence": round(float(item["score"]), 4)
                })
            
            st.subheader("Detected Entities")
            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.caption("Confidence represents the model's prediction score.")
        else:
            st.info("No named entities were detected.")

st.divider()
st.caption(f"Model Repository: sajida12/bert-base-multilingual-cased-wikiann-ner")
