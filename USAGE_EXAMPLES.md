# LinkedIn Integration - Usage Examples

## Quick Start

### 1. Install Dependencies

```bash
pip3 install -r requirements.txt
```

### 2. Set Up LinkedIn Credentials

Option A: Environment Variables (Recommended)
```bash
export LINKEDIN_CLIENT_ID="your_client_id_here"
export LINKEDIN_CLIENT_SECRET="your_client_secret_here"
export LINKEDIN_REDIRECT_URI="http://localhost:5000/linkedin/callback"
```

Option B: Edit config.py directly
```python
LINKEDIN_CLIENT_ID = 'your_client_id_here'
LINKEDIN_CLIENT_SECRET = 'your_client_secret_here'
```

### 3. Get LinkedIn API Credentials

1. Visit: https://www.linkedin.com/developers/apps
2. Create a new app
3. Add product: "Sign In with LinkedIn" and "Share on LinkedIn"
4. Set redirect URL: `http://localhost:5000/linkedin/callback`
5. Copy Client ID and Client Secret

## Running the Application

```bash
python3 app.py
```

The server will start at: `http://localhost:5000`

## Complete Workflow Examples

### Example 1: Post Latest Kubernetes Release

```bash
# Step 1: Get authorization URL
curl http://localhost:5000/linkedin/auth

# Output:
# {
#   "success": true,
#   "auth_url": "https://www.linkedin.com/oauth/v2/authorization?...",
#   "message": "Visit the auth_url to authorize the application"
# }

# Step 2: Visit the auth_url in your browser and authorize

# Step 3: After authorization, you'll get an access token
# Use it to post the latest K8s release

curl -X POST http://localhost:5000/linkedin/post-release \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'

# Output:
# {
#   "success": true,
#   "post_id": "urn:li:share:...",
#   "message": "Post created successfully",
#   "post_content": "🚀 Exciting News! Kubernetes v1.28.0 is here!..."
# }
```

### Example 2: Post Kubernetes Feature Spotlight

```bash
curl -X POST http://localhost:5000/linkedin/post-feature \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'
```

Sample Output Post:
```
⭐ Kubernetes Feature Spotlight: Self-Healing

Category: Reliability

Kubernetes automatically restarts failed containers, replaces and reschedules 
containers when nodes die, and kills containers that don't respond to health checks.

🚀 Why it matters:
This feature is essential for building robust, scalable cloud-native applications.

#Kubernetes #K8s #CloudNative #DevOps #ContainerOrchestration #Infrastructure
```

### Example 3: Post Weekly Kubernetes Update

```bash
curl -X POST http://localhost:5000/linkedin/post-weekly \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'
```

Sample Output Post:
```
🔥 Kubernetes Weekly Update - October 26, 2025

🚀 Latest Stable Version: v1.28.0
⭐ Total Core Features: 15+
☁️ Active Community: Growing daily!

💡 Why Kubernetes?
• Automated deployment and scaling
• Self-healing capabilities
• Service discovery and load balancing
• Storage orchestration
• Secret and configuration management

📊 Are you leveraging Kubernetes in your infrastructure?

#Kubernetes #K8s #CloudNative #DevOps #Microservices #SRE
```

### Example 4: Post Custom Content

```bash
curl -X POST http://localhost:5000/linkedin/post-custom \
  -H "Content-Type: application/json" \
  -d '{
    "access_token": "YOUR_ACCESS_TOKEN",
    "title": "5 Kubernetes Best Practices",
    "content": "Here are 5 essential best practices for running Kubernetes in production:\n\n1. Always set resource limits and requests\n2. Use namespaces for isolation\n3. Implement proper monitoring and logging\n4. Regular security audits\n5. Automate everything with GitOps"
  }'
```

### Example 5: Get Kubernetes Information (No Auth Required)

```bash
# Get latest releases
curl http://localhost:5000/k8s/releases?count=3

# Get latest stable release
curl http://localhost:5000/k8s/latest

# Get all unique K8s features
curl http://localhost:5000/k8s/features

# Get K8s news with parsed features
curl http://localhost:5000/k8s/news
```

## Automation Examples

### Cron Job Setup

Create a file: `/etc/cron.d/linkedin-k8s-posts`

```bash
# Post weekly update every Monday at 9 AM
0 9 * * 1 curl -X POST http://localhost:5000/linkedin/post-weekly -H "Content-Type: application/json" -d '{"access_token": "YOUR_TOKEN"}' >> /var/log/linkedin-posts.log 2>&1

# Post feature spotlight every Wednesday at 2 PM
0 14 * * 3 curl -X POST http://localhost:5000/linkedin/post-feature -H "Content-Type: application/json" -d '{"access_token": "YOUR_TOKEN"}' >> /var/log/linkedin-posts.log 2>&1

# Post tips every Friday at 10 AM
0 10 * * 5 curl -X POST http://localhost:5000/linkedin/post-tips -H "Content-Type: application/json" -d '{"access_token": "YOUR_TOKEN"}' >> /var/log/linkedin-posts.log 2>&1
```

### Python Script for Automation

```python
#!/usr/bin/env python3
import requests
import time

ACCESS_TOKEN = "your_access_token_here"
BASE_URL = "http://localhost:5000"

def post_to_linkedin(endpoint):
    """Post to LinkedIn via API"""
    url = f"{BASE_URL}{endpoint}"
    headers = {"Content-Type": "application/json"}
    data = {"access_token": ACCESS_TOKEN}
    
    response = requests.post(url, json=data, headers=headers)
    return response.json()

# Post different content types
endpoints = [
    "/linkedin/post-release",
    "/linkedin/post-feature",
    "/linkedin/post-tips",
    "/linkedin/post-weekly"
]

for endpoint in endpoints:
    print(f"Posting to {endpoint}...")
    result = post_to_linkedin(endpoint)
    
    if result.get('success'):
        print(f"✅ Success: {result.get('message')}")
        print(f"Post content preview: {result.get('post_content')[:100]}...")
    else:
        print(f"❌ Failed: {result.get('error')}")
    
    # Wait 5 minutes between posts to avoid rate limiting
    time.sleep(300)
```

### GitHub Actions Workflow

Create `.github/workflows/linkedin-post.yml`:

```yaml
name: Post to LinkedIn

on:
  schedule:
    # Run every Monday at 9 AM UTC
    - cron: '0 9 * * 1'
  workflow_dispatch:  # Allow manual trigger

jobs:
  post-to-linkedin:
    runs-on: ubuntu-latest
    
    steps:
      - name: Post Weekly Update
        run: |
          curl -X POST ${{ secrets.API_URL }}/linkedin/post-weekly \
            -H "Content-Type: application/json" \
            -d '{"access_token": "${{ secrets.LINKEDIN_TOKEN }}"}'
      
      - name: Wait 5 minutes
        run: sleep 300
      
      - name: Post Feature Spotlight
        run: |
          curl -X POST ${{ secrets.API_URL }}/linkedin/post-feature \
            -H "Content-Type: application/json" \
            -d '{"access_token": "${{ secrets.LINKEDIN_TOKEN }}"}'
```

### Docker Deployment

Create a `docker-compose.yml`:

```yaml
version: '3.8'

services:
  linkedin-k8s-api:
    build: .
    ports:
      - "5000:5000"
    environment:
      - LINKEDIN_CLIENT_ID=${LINKEDIN_CLIENT_ID}
      - LINKEDIN_CLIENT_SECRET=${LINKEDIN_CLIENT_SECRET}
      - LINKEDIN_REDIRECT_URI=http://localhost:5000/linkedin/callback
      - SECRET_KEY=${SECRET_KEY}
    restart: unless-stopped
```

Run with:
```bash
docker-compose up -d
```

## Testing Without LinkedIn

You can test the Kubernetes features and content generation without LinkedIn authentication:

```bash
# Get K8s features
curl http://localhost:5000/k8s/features | jq

# Get latest releases
curl http://localhost:5000/k8s/releases | jq

# Get latest stable release
curl http://localhost:5000/k8s/latest | jq
```

## Troubleshooting

### Issue: "No access token available"

**Solution:**
1. Make sure you've completed the OAuth flow
2. Or provide `access_token` in request body
3. Check if token has expired (LinkedIn tokens expire after 60 days)

### Issue: "Failed to fetch Kubernetes information"

**Solution:**
1. Check internet connection
2. GitHub API has rate limits (60 requests/hour without auth)
3. Wait and try again

### Issue: "Post creation failed"

**Solution:**
1. Verify LinkedIn app permissions
2. Check if access token is valid
3. Ensure app is approved for posting
4. Check LinkedIn API rate limits

### Issue: Module not found errors

**Solution:**
```bash
pip3 install -r requirements.txt
```

## Rate Limits

### LinkedIn API Limits
- 100 posts per day per user
- 500 API calls per day per app

### GitHub API Limits
- 60 requests per hour (unauthenticated)
- 5000 requests per hour (authenticated)

## Best Practices

1. **Token Management**
   - Store tokens securely
   - Refresh tokens before expiry
   - Never commit tokens to git

2. **Content Strategy**
   - Post 1-3 times per day maximum
   - Vary content types
   - Engage with comments

3. **Monitoring**
   - Log all API calls
   - Track post performance
   - Monitor rate limits

4. **Error Handling**
   - Implement retry logic
   - Handle rate limit errors
   - Log failures for debugging

## Advanced Usage

### Custom Content Templates

Modify `content_generator.py` to add your own templates:

```python
def generate_my_custom_post(self, data):
    intro = f"{self.emojis['rocket']} My Custom Template"
    content = f"\n\n{data['content']}\n\n"
    hashtags = ' '.join(random.sample(self.hashtags, 5))
    return f"{intro}{content}{hashtags}"
```

### Add More Kubernetes Features

Edit `k8s_features.py` to add more features:

```python
{
    'name': 'Your Feature Name',
    'description': 'Detailed description...',
    'category': 'Category Name'
}
```

### Webhook Integration

Add webhook support to receive notifications:

```python
@app.route('/webhook/k8s-release', methods=['POST'])
def webhook_k8s_release():
    data = request.get_json()
    # Process webhook data
    # Auto-post to LinkedIn
    return jsonify({'success': True})
```

## Support

For issues or questions:
1. Check the LINKEDIN_INTEGRATION_GUIDE.md
2. Review error logs
3. Verify API credentials
4. Test with simple curl commands first

## License

Open source - feel free to modify and extend!
