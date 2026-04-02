from transformers import pipeline
from langchain_community.llms import HuggingFacePipeline

def load_llm():
    pipe = pipeline(
        task="text2text-generation",
        model="google/flan-t5-base",
        max_new_tokens=100,
        do_sample=False,
        truncation=True
    )
    return HuggingFacePipeline(pipeline=pipe)