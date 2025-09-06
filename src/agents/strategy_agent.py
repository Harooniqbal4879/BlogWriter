from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from typing import TypedDict

class StrategyState(TypedDict):
    topic: str

class StrategyAgent:
    def __init__(self, config):
        self.model_name = config.get('model', 'gpt-3.5-turbo')
        self.temperature = config.get('temperature', 0.7)
        self.max_tokens = config.get('max_tokens', 1000)
        self.llm = ChatOpenAI(model=self.model_name, temperature=self.temperature, max_tokens=self.max_tokens)
        self.prompt = PromptTemplate.from_template(
            """
            Provide a detailed content marketing strategy for: {topic}
            """
        )

    def generate(self, topic):
        state = {'topic': topic}
        response = self.llm([HumanMessage(content=self.prompt.format(topic=topic))])
        print('StrategyAgent LLM response:', response)
        return {**state, 'strategy': response.content}
