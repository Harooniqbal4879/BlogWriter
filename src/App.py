import os
from dotenv import load_dotenv
import streamlit as st

# If file is named content_orchestrator.py
from content_orchestrator import ContentMarketingOrchestrator

# Load environment variables from .env file
load_dotenv()

# Example: Accessing environment variables
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
LANGCHAIN_API_KEY = os.getenv('LANGCHAIN_API_KEY')

# Add more configuration as needed

def print_env():
    print('OPENAI_API_KEY:', OPENAI_API_KEY)
    print('LANGCHAIN_API_KEY:', LANGCHAIN_API_KEY)

if __name__ == "__main__":
    print_env()

# Streamlit UI setup
st.set_page_config(
    page_title="AI Content Marketing Assistant",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI Content Marketing Assistant")
st.markdown("*Multi-Agent Content Creation System*")

# Sidebar configuration
with st.sidebar:
    st.header("Configuration")
    
    # API Key input
    openai_key = st.text_input(
        "OpenAI API Key", 
        type="password",
        help="Required for content generation"
    )
    
    serp_key = st.text_input(
        "SERP API Key (Optional)", 
        type="password",
        help="For enhanced web research"
    )
    
    # Model selection
    model = st.selectbox(
        "Model",
        ["gpt-4", "gpt-3.5-turbo"],
        help="Choose the AI model"
    )
    
    # Advanced settings
    with st.expander("Advanced Settings"):
        temperature = st.slider("Temperature", 0.0, 1.0, 0.7)
        max_tokens = st.slider("Max Tokens", 500, 3000, 2000)
    
# Main interface
if not openai_key:
    st.warning("Please enter your OpenAI API key in the sidebar to continue.")
    st.stop()

# Define Config class for configuration settings
class Config:
    def __init__(self, openai_api_key, serp_api_key, model, temperature, max_tokens):
        self.openai_api_key = openai_api_key
        self.serp_api_key = serp_api_key
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens

# Initialize orchestrator
config = Config(
    openai_api_key=openai_key,
    serp_api_key=serp_key,
    model=model,
    temperature=temperature,
    max_tokens=max_tokens
)

if 'orchestrator' not in st.session_state:
    st.session_state.orchestrator = ContentMarketingOrchestrator(config.__dict__)

if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []

# Chat interface
st.header("💬 Content Creation Chat")

# Display conversation history
for i, message in enumerate(st.session_state.conversation_history):
    if message['role'] == 'user':
        with st.chat_message("user"):
            st.write(message['content'])
    else:
        with st.chat_message("assistant"):
            st.write(message['content'])

# User input
user_input = st.chat_input("Describe the content you want to create...")

if user_input:
    # Add user message to history
    st.session_state.conversation_history.append({
        'role': 'user',
        'content': user_input
    })
    
    with st.chat_message("user"):
        st.write(user_input)
    
    # Process request
    with st.chat_message("assistant"):
        with st.spinner("Creating content with AI agents..."):
            result = st.session_state.orchestrator.process_request(
                user_input,
                st.session_state.conversation_history
            )
        
        # Display results
        if result['metadata']['success']:
            st.success("Content created successfully!")
            
            # Create tabs for different content types
            tabs = st.tabs(["📊 Overview", "📝 Blog", "💼 LinkedIn", "🎨 Images", "📈 Strategy"])
            
            with tabs[0]:  # Overview
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Quality Score", f"{result['metadata'].get('quality_score', 0)}/100")
                with col2:
                    st.metric("Content Type", result['content_type'].title())
                with col3:
                    st.metric("Generated Items", len([k for k in result['generated_content'] if result['generated_content'][k]]))
            
            with tabs[1]:  # Blog
                blog_result = result['generated_content'].get('blog')
                if blog_result:
                    st.markdown("### SEO-Optimized Blog Post")
                    # If the result is an object with .content, display that
                    if hasattr(blog_result, 'content'):
                        st.markdown(blog_result.content)
                    else:
                        st.markdown(str(blog_result))
                    if result['generated_content'].get('blog_metadata'):
                        meta = result['generated_content']['blog_metadata']
                        st.info(f"📊 {meta.get('word_count', 0)} words • {meta.get('estimated_read_time', 0)} min read")
                else:
                    st.info("No blog content generated for this request.")
            
            with tabs[2]:  # LinkedIn
                if result['generated_content'].get('linkedin'):
                    st.markdown("### LinkedIn Post")
                    st.markdown(result['generated_content']['linkedin'])
                    
                    if result['generated_content'].get('linkedin_metadata'):
                        meta = result['generated_content']['linkedin_metadata']
                        st.info(f"📊 Engagement Score: {meta.get('engagement_score', 0)}/100 • {len(meta.get('hashtags', []))} hashtags")
                else:
                    st.info("No LinkedIn content generated for this request.")
            
            with tabs[3]:  # Images
                if result['images']:
                    st.markdown("### Generated Images")
                    for i, image in enumerate(result['images']):
                        if image.startswith('http'):
                            st.image(image, caption=f"Generated Image {i+1}")
                        else:
                            st.markdown(f"**Image Concept {i+1}:**")
                            st.markdown(image)
                else:
                    st.info("No images generated for this request.")
            
            with tabs[4]:  # Strategy
                if result['generated_content'].get('strategy'):
                    st.markdown("### Content Strategy Recommendations")
                    st.markdown(result['generated_content']['strategy'])
                else:
                    st.info("No strategy content generated for this request.")
            
            # Research data (collapsible)
            if result['research_data'].get('content'):
                with st.expander("🔍 Research Data"):
                    st.markdown(result['research_data']['content'])
            
        else:
            st.error("Content creation failed!")
            st.error(f"Errors: {', '.join(result['error_log'])}")
    
    # Add assistant response to history
    st.session_state.conversation_history.append({
        'role': 'assistant',
        'content': f"Generated {result['content_type']} content with quality score: {result['metadata'].get('quality_score', 0)}/100"
    })

# Clear conversation button
if st.button("🗑️ Clear Conversation"):
    st.session_state.conversation_history = []
    st.rerun()
