import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from langgraph.graph import StateGraph, END
from typing import TypedDict

class BlogState(TypedDict):
    topic: str

class BlogAgent:
    def __init__(self, config):
        self.model_name = config.get('model', 'gpt-3.5-turbo')
        self.temperature = config.get('temperature', 0.7)
        self.max_tokens = config.get('max_tokens', 2000)
        self.llm = ChatOpenAI(model=self.model_name, temperature=self.temperature, max_tokens=self.max_tokens)
        self.prompt = PromptTemplate.from_template(
            """
            Write a detailed, SEO-optimized blog post about '{topic}'.
            """
        )

    def generate(self, topic):
        state = {'topic': topic}
        prompt = (
            f"You are an expert blog writer. Write a detailed, well-researched, and human-readable blog post about '{topic}'. "
            "The blog should include an engaging introduction, clear structure with headings, relevant facts and statistics, and a concise summary. "
            "Use natural language, avoid technical jargon, and ensure the content is accessible to a general audience. "
            "Do not include any gibberish, special characters, or formatting issues. Remove any repeated or irrelevant phrases. "
            "Format the output with clear paragraphs and headings."
        )
        response = self.llm([HumanMessage(content=prompt)])
        print('BlogAgent LLM response:', response)
        # Clean up output: remove unwanted carriage returns, gibberish, and excessive whitespace
        cleaned_content = response.content.replace('\n\n', '\n').replace('\r', '').replace('13trilliontotheglobaleconomyby2030.AI', '').strip()
        cleaned_content = '\n'.join([line.strip() for line in cleaned_content.splitlines() if line.strip()])
        return {**state, 'blog': cleaned_content}
