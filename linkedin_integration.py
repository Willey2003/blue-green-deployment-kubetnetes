"""
LinkedIn API Integration Module
Handles OAuth authentication and posting to LinkedIn
"""
import requests
import json
from urllib.parse import urlencode
from config import Config

class LinkedInIntegration:
    def __init__(self):
        self.client_id = Config.LINKEDIN_CLIENT_ID
        self.client_secret = Config.LINKEDIN_CLIENT_SECRET
        self.redirect_uri = Config.LINKEDIN_REDIRECT_URI
        self.access_token = None
        self.user_id = None
        
    def get_authorization_url(self):
        """
        Generate LinkedIn OAuth authorization URL
        """
        params = {
            'response_type': 'code',
            'client_id': self.client_id,
            'redirect_uri': self.redirect_uri,
            'scope': ' '.join(Config.LINKEDIN_SCOPES)
        }
        auth_url = f"{Config.LINKEDIN_AUTH_URL}?{urlencode(params)}"
        return auth_url
    
    def exchange_code_for_token(self, authorization_code):
        """
        Exchange authorization code for access token
        """
        data = {
            'grant_type': 'authorization_code',
            'code': authorization_code,
            'redirect_uri': self.redirect_uri,
            'client_id': self.client_id,
            'client_secret': self.client_secret
        }
        
        try:
            response = requests.post(Config.LINKEDIN_TOKEN_URL, data=data)
            response.raise_for_status()
            token_data = response.json()
            self.access_token = token_data.get('access_token')
            return {
                'success': True,
                'access_token': self.access_token,
                'expires_in': token_data.get('expires_in')
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def set_access_token(self, token):
        """
        Set access token manually
        """
        self.access_token = token
    
    def get_user_profile(self):
        """
        Get LinkedIn user profile information
        """
        if not self.access_token:
            return {'success': False, 'error': 'No access token available'}
        
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
        
        try:
            # Get user profile
            response = requests.get(
                f"{Config.LINKEDIN_API_BASE}/me",
                headers=headers
            )
            response.raise_for_status()
            profile_data = response.json()
            self.user_id = profile_data.get('id')
            
            return {
                'success': True,
                'profile': profile_data
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def create_post(self, text, link_url=None, link_title=None):
        """
        Create a post on LinkedIn
        
        Args:
            text: The main text content of the post
            link_url: Optional URL to share
            link_title: Optional title for the link
        """
        if not self.access_token:
            return {'success': False, 'error': 'No access token available'}
        
        if not self.user_id:
            # Try to get user profile first
            profile_result = self.get_user_profile()
            if not profile_result['success']:
                return profile_result
        
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json',
            'X-Restli-Protocol-Version': '2.0.0'
        }
        
        # Construct the post payload
        post_data = {
            'author': f'urn:li:person:{self.user_id}',
            'lifecycleState': 'PUBLISHED',
            'specificContent': {
                'com.linkedin.ugc.ShareContent': {
                    'shareCommentary': {
                        'text': text
                    },
                    'shareMediaCategory': 'NONE'
                }
            },
            'visibility': {
                'com.linkedin.ugc.MemberNetworkVisibility': 'PUBLIC'
            }
        }
        
        # Add link if provided
        if link_url:
            post_data['specificContent']['com.linkedin.ugc.ShareContent']['shareMediaCategory'] = 'ARTICLE'
            post_data['specificContent']['com.linkedin.ugc.ShareContent']['media'] = [{
                'status': 'READY',
                'originalUrl': link_url,
                'title': {
                    'text': link_title or link_url
                }
            }]
        
        try:
            response = requests.post(
                f"{Config.LINKEDIN_API_BASE}/ugcPosts",
                headers=headers,
                json=post_data
            )
            response.raise_for_status()
            
            return {
                'success': True,
                'post_id': response.json().get('id'),
                'message': 'Post created successfully'
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e),
                'response': e.response.text if hasattr(e, 'response') else None
            }
    
    def create_text_post(self, text):
        """
        Create a simple text post
        """
        return self.create_post(text)
    
    def create_link_post(self, text, url, title):
        """
        Create a post with a link
        """
        return self.create_post(text, url, title)
