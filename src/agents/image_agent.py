from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain.prompts import PromptTemplate
from openai import OpenAI
from typing import TypedDict, Optional, List, Union
import os
import requests
from PIL import Image
import io
import base64

class ImageState(TypedDict):
    topic: str

class ImageAgent:
    def __init__(self, config):
        self.model_name = config.get('model', 'gpt-3.5-turbo')
        self.temperature = config.get('temperature', 0.7)
        self.max_tokens = config.get('max_tokens', 150)
        
        # Initialize OpenAI client for DALL-E
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # LLM for prompt generation (optional - can use fixed prompts)
        self.llm = ChatOpenAI(
            model=self.model_name, 
            temperature=self.temperature, 
            max_tokens=self.max_tokens
        )
        
        # Template for generating dynamic prompts based on topic
        self.prompt_template = PromptTemplate.from_template(
            """
            Create a detailed, vivid prompt for DALL-E image generation about: {topic}
            
            The prompt should be:
            - Descriptive and specific
            - Include visual style (e.g., "digital art", "photorealistic", "illustration")
            - Mention colors, lighting, and composition
            - Be under 400 characters
            
            Topic: {topic}
            
            Image prompt:
            """
        )

    def generate_prompt(self, topic: str) -> str:
        """Generate a dynamic prompt based on the topic"""
        try:
            prompt_chain = self.prompt_template | self.llm
            response = prompt_chain.invoke({"topic": topic})
            return response.content.strip()
        except Exception as e:
            print(f"Prompt generation failed: {e}")
            # Fallback to a generic prompt
            return f"A high-quality digital illustration representing {topic}, modern style, vibrant colors, professional composition"

    def generate_image(self, prompt: str, size: str = "1024x1024") -> Optional[str]:
        """Generate image using DALL-E and return URL"""
        try:
            response = self.openai_client.images.generate(
                model="dall-e-3",  # Use DALL-E 3 for better quality
                prompt=prompt,
                size=size,
                quality="standard",  # or "hd" for higher quality
                n=1
            )
            return response.data[0].url
        except Exception as e:
            print(f"DALL-E image generation failed: {e}")
            try:
                # Fallback to DALL-E 2
                response = self.openai_client.images.generate(
                    model="dall-e-2",
                    prompt=prompt[:1000],  # DALL-E 2 has shorter prompt limit
                    size="1024x1024",
                    n=1
                )
                return response.data[0].url
            except Exception as e2:
                print(f"DALL-E 2 fallback also failed: {e2}")
                return None

    def download_image(self, image_url: str, filename: str = None) -> Optional[str]:
        """Download image from URL and save locally"""
        try:
            response = requests.get(image_url)
            response.raise_for_status()
            
            if not filename:
                filename = f"generated_image_{hash(image_url) % 100000}.png"
            
            # Save image
            with open(filename, 'wb') as f:
                f.write(response.content)
            
            print(f"Image saved as: {filename}")
            return filename
        except Exception as e:
            print(f"Failed to download image: {e}")
            return None

    def generate(self, blog_content: str, save_locally: bool = False) -> dict:
        """
        Main method to generate image based on blog content
        Args:
            blog_content: The full blog post text to use for image prompt generation
            save_locally: Whether to download and save image locally
        Returns:
            Dictionary containing image_url, prompt_used, and local_path (if saved)
        """
        # Generate prompt dynamically from blog content
        image_prompt = self.generate_prompt(blog_content)
        print(f"Using prompt: {image_prompt[:100]}...")
        # Generate image
        image_url = self.generate_image(image_prompt)
        result = {
            'prompt_used': image_prompt,
            'image_url': image_url,
            'blog_content': blog_content,
            'local_path': None
        }
        # Download image if requested and URL is available
        if save_locally and image_url:
            local_path = self.download_image(image_url, "generated_image.png")
            result['local_path'] = local_path
        return result

# Usage example
if __name__ == "__main__":
    # Test the agent
    config = {
        'model': 'gpt-3.5-turbo',
        'temperature': 0.7,
        'max_tokens': 150
    }
    
    agent = ImageAgent(config)
    
    # Test topics
    topics = [
        "AI generated images and NASA space exploration",
        "Machine learning in astronomy",
        "Future of space technology"
    ]
    
    for topic in topics:
        print(f"\n--- Generating image for: {topic} ---")
        result = agent.generate(topic, use_dynamic_prompt=True, save_locally=True)
        
        if result['image_url']:
            print(f"✅ Image generated successfully!")
            print(f"🔗 URL: {result['image_url']}")
            if result['local_path']:
                print(f"💾 Saved locally: {result['local_path']}")
        else:
            print(f"❌ Image generation failed")
            print(f"📝 Prompt was: {result['prompt_used']}")