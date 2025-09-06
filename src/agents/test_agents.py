from agents.blog_agent import BlogAgent
from agents.image_agent import ImageAgent
from agents.linkedin_agent import LinkedInAgent
from agents.strategy_agent import StrategyAgent

if __name__ == "__main__":
    config = {
        'model': 'gpt-3.5-turbo',
        'temperature': 0.7,
        'max_tokens': 500
    }
    topic = "AI in Content Marketing"
    print("Testing BlogAgent...")
    blog_agent = BlogAgent(config)
    print(blog_agent.generate(topic))

    print("Testing ImageAgent...")
    image_agent = ImageAgent(config)
    print(image_agent.generate(topic))

    print("Testing LinkedInAgent...")
    linkedin_agent = LinkedInAgent(config)
    print(linkedin_agent.generate(topic))

    print("Testing StrategyAgent...")
    strategy_agent = StrategyAgent(config)
    print(strategy_agent.generate(topic))
