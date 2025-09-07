# BlogWriter Architecture Design Document

## Overview
BlogWriter is an AI-powered multi-agent content marketing platform built with Python and Streamlit. It automates blog, image, LinkedIn, and strategy content creation, and supports LinkedIn auto-posting via OAuth2. The system is modular, extensible, and ready for cloud deployment.

---

## High-Level Architecture

```
+-------------------+
|   User Interface  |
|   (Streamlit UI)  |
+-------------------+
          |
          v
+-------------------+
| Content Orchestrator|
+-------------------+
          |
          v
+-------------------+-------------------+-------------------+-------------------+
|   Blog Agent      |   Image Agent     | LinkedIn Agent    | Strategy Agent    |
+-------------------+-------------------+-------------------+-------------------+
          |                |                |                |
          v                v                v                v
+--------------------------------------------------------------------------+
| External APIs: OpenAI, LangChain, LinkedIn API, DALL-E, SERPAPI           |
+--------------------------------------------------------------------------+
```

---

## Components

### 1. User Interface (Streamlit)
- Sidebar: API keys, model selection, LinkedIn credentials, ngrok tunnel activation
- Main: Chat interface, content tabs (Blog, LinkedIn, Images, Strategy), auto-posting controls

### 2. Content Orchestrator
- Coordinates agent calls and post-processing
- Passes blog content to image agent for context-aware image generation
- Handles conversation history and result formatting

### 3. Agents
- **BlogAgent**: Generates SEO-optimized, human-readable blog posts
- **ImageAgent**: Creates image prompts and generates images via DALL-E, based on blog content
- **LinkedInAgent**: Crafts detailed LinkedIn posts with hashtags and calls to action
- **StrategyAgent**: Provides content marketing strategy recommendations
- **LinkedInPostingAgent**: Handles OAuth2 authentication and posts content to LinkedIn via API

### 4. External Integrations
- **OpenAI**: LLMs for text and image generation
- **LangChain/LangGraph**: Orchestration and agent framework
- **LinkedIn API**: OAuth2 and post publishing
- **SERPAPI**: Web research (optional)
- **ngrok**: Public endpoint for OAuth2 redirect

---

## Data Flow
1. User enters topic and config in Streamlit UI
2. Orchestrator triggers BlogAgent → generates blog
3. Blog content passed to ImageAgent → generates image prompt and image
4. LinkedInAgent and StrategyAgent generate respective outputs
5. Results displayed in UI tabs
6. User can auto-post LinkedIn content via LinkedInPostingAgent

---

## Deployment
- Local: Python venv, Streamlit
- Cloud: EC2 (manual), Docker/ECS (containerized)
- Secrets: .env file (local), environment variables (cloud)
- OAuth2: ngrok for local, public DNS for cloud

---

## Security
- Secrets never committed to GitHub
- .env in .gitignore
- LinkedIn credentials input via UI (for dev), environment variables for production

---

## Extensibility
- Add new agents by subclassing base agent
- Integrate more APIs (e.g., Twitter, Facebook)
- Enhance UI with more controls and analytics

---

## Diagram

```
+-------------------+
|   Streamlit UI    |
+-------------------+
          |
          v
+-------------------+
| Content Orchestrator|
+-------------------+
          |
          v
+-------------------+-------------------+-------------------+-------------------+
| BlogAgent         | ImageAgent        | LinkedInAgent     | StrategyAgent     |
+-------------------+-------------------+-------------------+-------------------+
          |
          v
+-------------------+
| LinkedInPostingAgent|
+-------------------+
          |
          v
+-------------------+
| External APIs      |
+-------------------+
```

---

## References
- [Streamlit Documentation](https://docs.streamlit.io/)
- [OpenAI API](https://platform.openai.com/docs/)
- [LinkedIn API](https://docs.microsoft.com/en-us/linkedin/)
- [LangChain](https://python.langchain.com/)
- [ngrok](https://ngrok.com/)
