"""
Configuration file for LinkedIn API integration
"""
import os

class Config:
    # LinkedIn API Credentials
    # Get these from: https://www.linkedin.com/developers/apps
    LINKEDIN_CLIENT_ID = os.getenv('LINKEDIN_CLIENT_ID', 'your_client_id_here')
    LINKEDIN_CLIENT_SECRET = os.getenv('LINKEDIN_CLIENT_SECRET', 'your_client_secret_here')
    LINKEDIN_REDIRECT_URI = os.getenv('LINKEDIN_REDIRECT_URI', 'http://localhost:5000/linkedin/callback')
    
    # LinkedIn API URLs
    LINKEDIN_AUTH_URL = 'https://www.linkedin.com/oauth/v2/authorization'
    LINKEDIN_TOKEN_URL = 'https://www.linkedin.com/oauth/v2/accessToken'
    LINKEDIN_API_BASE = 'https://api.linkedin.com/v2'
    
    # Scopes required for posting
    LINKEDIN_SCOPES = ['w_member_social', 'r_liteprofile']
    
    # Kubernetes Release API
    K8S_GITHUB_API = 'https://api.github.com/repos/kubernetes/kubernetes'
    K8S_RELEASE_NOTES_URL = 'https://kubernetes.io/docs/setup/release/notes/'
    
    # Application settings
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
    DEBUG = os.getenv('DEBUG', 'True') == 'True'
