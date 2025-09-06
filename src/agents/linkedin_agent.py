from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from typing import TypedDict

class LinkedInState(TypedDict):
    topic: str

class LinkedInAgent:
    def __init__(self, config):
        self.model_name = config.get('model', 'gpt-3.5-turbo')
        self.temperature = config.get('temperature', 0.7)
        self.max_tokens = config.get('max_tokens', 500)
        self.llm = ChatOpenAI(model=self.model_name, temperature=self.temperature, max_tokens=self.max_tokens)
        self.prompt = PromptTemplate.from_template(
            """
            Write a detailed, engaging, and professional LinkedIn post about '{topic}'.
            - Start with a strong hook or insight.
            - Summarize key points and provide actionable advice or lessons learned.
            - Include relevant statistics, expert opinions, or recent trends.
            - Use a conversational and motivational tone.
            - Add a clear call to action for your network (e.g., comment, share, connect, visit website).
            - Use 3-5 relevant hashtags.
            - Make the post at least 5-7 sentences long.
            """
        )

    def generate(self, topic):
        state = {'topic': topic}
        response = self.llm([HumanMessage(content=self.prompt.format(topic=topic))])
        print('LinkedInAgent LLM response:', response)
        return {**state, 'linkedin': response.content}
