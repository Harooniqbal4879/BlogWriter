import requests
import os

class LinkedInPostingAgent:
    def __init__(self, client_id=None, client_secret=None, redirect_uri=None):
        # For security, use environment variables or a secure vault
        self.client_id = client_id or os.getenv("LINKEDIN_CLIENT_ID")
        self.client_secret = client_secret or os.getenv("LINKEDIN_CLIENT_SECRET")
        self.redirect_uri = redirect_uri or os.getenv("LINKEDIN_REDIRECT_URI")
        self.access_token = None  # Store securely, not in code

    def get_authorization_url(self):
        return (
            f"https://www.linkedin.com/oauth/v2/authorization"
            f"?response_type=code"
            f"&client_id={self.client_id}"
            f"&redirect_uri={self.redirect_uri}"
            f"&scope=w_member_social"
        )

    def fetch_access_token(self, authorization_code):
        url = "https://www.linkedin.com/oauth/v2/accessToken"
        data = {
            "grant_type": "authorization_code",
            "code": authorization_code,
            "redirect_uri": self.redirect_uri,
            "client_id": self.client_id,
            "client_secret": self.client_secret,
        }
        response = requests.post(url, data=data)
        response.raise_for_status()
        self.access_token = response.json()["access_token"]

    def post_linkedin(self, post_text, linkedin_urn):
        url = "https://api.linkedin.com/v2/ugcPosts"
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }
        payload = {
            "author": f"urn:li:person:{linkedin_urn}",
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {"text": post_text},
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}
        }
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()

# Usage:
# agent = LinkedInPostingAgent(client_id, client_secret, redirect_uri)
# print(agent.get_authorization_url())
# After user authorizes, use agent.fetch_access_token(auth_code)
# agent.post_linkedin(post_text, linkedin_urn)
