# LinkedIn Integration for Kubernetes Updates

This project integrates LinkedIn API to automatically post updates about Kubernetes features, releases, and news.

## Features

✅ **LinkedIn OAuth Authentication** - Secure OAuth 2.0 flow
✅ **Kubernetes Release Tracking** - Fetch latest K8s releases from GitHub
✅ **Unique Features Database** - Curated list of 15+ unique K8s features
✅ **Content Generation** - Automatically generate engaging LinkedIn posts
✅ **Multiple Post Types** - Release announcements, feature spotlights, tips, weekly updates
✅ **RESTful API** - Easy-to-use endpoints for all operations

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get LinkedIn API Credentials

1. Go to [LinkedIn Developers](https://www.linkedin.com/developers/apps)
2. Create a new app
3. Add redirect URL: `http://localhost:5000/linkedin/callback`
4. Request access to the following products:
   - Sign In with LinkedIn
   - Share on LinkedIn
5. Copy your Client ID and Client Secret

### 3. Configure Environment Variables

Set the following environment variables:

```bash
export LINKEDIN_CLIENT_ID="your_client_id"
export LINKEDIN_CLIENT_SECRET="your_client_secret"
export LINKEDIN_REDIRECT_URI="http://localhost:5000/linkedin/callback"
export SECRET_KEY="your-secret-key"
```

Or edit `config.py` directly (not recommended for production).

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## API Endpoints

### General Endpoints

#### `GET /`
Get API documentation and available endpoints.

#### `GET /ping`
Health check endpoint.

### LinkedIn Authentication

#### `GET /linkedin/auth`
Start the LinkedIn OAuth flow. Returns an authorization URL.

**Response:**
```json
{
  "success": true,
  "auth_url": "https://www.linkedin.com/oauth/v2/authorization?...",
  "message": "Visit the auth_url to authorize the application"
}
```

#### `GET /linkedin/callback`
OAuth callback endpoint (handled automatically after authorization).

#### `POST /linkedin/set-token`
Manually set an access token if you already have one.

**Request Body:**
```json
{
  "access_token": "your_access_token"
}
```

### Kubernetes Information

#### `GET /k8s/releases?count=5`
Get latest Kubernetes releases.

**Response:**
```json
{
  "success": true,
  "releases": [
    {
      "version": "v1.28.0",
      "name": "Kubernetes v1.28.0",
      "published_at": "2023-08-15T...",
      "url": "https://github.com/kubernetes/kubernetes/releases/tag/v1.28.0"
    }
  ]
}
```

#### `GET /k8s/latest`
Get the latest stable Kubernetes release.

#### `GET /k8s/features`
Get unique Kubernetes features with descriptions.

**Response:**
```json
{
  "success": true,
  "features": [
    {
      "name": "Self-Healing",
      "description": "Kubernetes automatically restarts failed containers...",
      "category": "Reliability"
    }
  ],
  "count": 15
}
```

#### `GET /k8s/news`
Get latest Kubernetes news with parsed features.

### LinkedIn Posting

All posting endpoints require authentication. You can either:
1. Authenticate via OAuth first (`/linkedin/auth`)
2. Provide `access_token` in the request body

#### `POST /linkedin/post-release`
Post the latest Kubernetes release to LinkedIn.

**Request Body (optional):**
```json
{
  "access_token": "your_access_token"
}
```

**Response:**
```json
{
  "success": true,
  "post_id": "urn:li:share:...",
  "message": "Post created successfully",
  "post_content": "🚀 Exciting News! Kubernetes v1.28.0 is here!..."
}
```

#### `POST /linkedin/post-feature`
Post a random Kubernetes feature spotlight.

#### `POST /linkedin/post-tips`
Post Kubernetes tips and tricks.

#### `POST /linkedin/post-weekly`
Post a weekly Kubernetes update.

#### `POST /linkedin/post-custom`
Post custom content to LinkedIn.

**Request Body:**
```json
{
  "access_token": "your_access_token",
  "title": "Custom Title",
  "content": "Your custom content here"
}
```

## Usage Examples

### 1. Authenticate with LinkedIn

```bash
# Get authorization URL
curl http://localhost:5000/linkedin/auth

# Visit the returned auth_url in your browser
# After authorization, you'll be redirected back with an access token
```

### 2. Get Kubernetes Features

```bash
curl http://localhost:5000/k8s/features
```

### 3. Post Latest K8s Release

```bash
curl -X POST http://localhost:5000/linkedin/post-release \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'
```

### 4. Post Feature Spotlight

```bash
curl -X POST http://localhost:5000/linkedin/post-feature \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'
```

### 5. Post Custom Content

```bash
curl -X POST http://localhost:5000/linkedin/post-custom \
  -H "Content-Type: application/json" \
  -d '{
    "access_token": "YOUR_ACCESS_TOKEN",
    "title": "Kubernetes Best Practices",
    "content": "Here are 5 best practices for running Kubernetes in production..."
  }'
```

## Post Types

### 1. Release Announcement
Automatically fetches the latest Kubernetes release and creates an engaging post with:
- Version number
- Key features
- Release URL
- Relevant hashtags

### 2. Feature Spotlight
Highlights a specific Kubernetes feature with:
- Feature name and category
- Detailed description
- Why it matters
- Use cases

### 3. Tips & Tricks
Shares multiple Kubernetes features as pro tips:
- List of 5 powerful features
- Categories
- Call to action for engagement

### 4. Weekly Update
Comprehensive weekly update including:
- Latest version
- Feature count
- Community highlights
- Key capabilities overview

### 5. Custom Post
Flexible custom content with:
- Your own title
- Your own content
- Automatic hashtag generation

## Kubernetes Features Covered

The system tracks and can post about these unique Kubernetes features:

1. **Self-Healing** - Automatic container restart and rescheduling
2. **Horizontal Pod Autoscaling** - Dynamic scaling based on metrics
3. **Service Discovery & Load Balancing** - Built-in networking
4. **Automated Rollouts & Rollbacks** - Safe deployment strategies
5. **Secret & Configuration Management** - Secure config handling
6. **Storage Orchestration** - Flexible storage mounting
7. **Batch Execution** - Job and CronJob management
8. **IPv4/IPv6 Dual-Stack** - Modern networking support
9. **Custom Resource Definitions** - API extensibility
10. **StatefulSets** - Stateful application management
11. **DaemonSets** - Node-level pod deployment
12. **Network Policies** - Traffic control and security
13. **Resource Quotas** - Resource management per namespace
14. **Pod Security Standards** - Security policy enforcement
15. **Multi-Tenancy Support** - Namespace isolation

## Automation Ideas

### Schedule Regular Posts

Use cron jobs to automatically post updates:

```bash
# Post weekly update every Monday at 9 AM
0 9 * * 1 curl -X POST http://localhost:5000/linkedin/post-weekly -H "Content-Type: application/json" -d '{"access_token": "YOUR_TOKEN"}'

# Post feature spotlight every Wednesday at 2 PM
0 14 * * 3 curl -X POST http://localhost:5000/linkedin/post-feature -H "Content-Type: application/json" -d '{"access_token": "YOUR_TOKEN"}'

# Post tips every Friday at 10 AM
0 10 * * 5 curl -X POST http://localhost:5000/linkedin/post-tips -H "Content-Type: application/json" -d '{"access_token": "YOUR_TOKEN"}'
```

### CI/CD Integration

Integrate with your CI/CD pipeline to post when new K8s versions are deployed:

```yaml
# GitHub Actions example
- name: Post to LinkedIn
  run: |
    curl -X POST http://your-server:5000/linkedin/post-release \
      -H "Content-Type: application/json" \
      -d '{"access_token": "${{ secrets.LINKEDIN_TOKEN }}"}'
```

## Security Best Practices

1. **Never commit credentials** - Use environment variables
2. **Rotate access tokens** - LinkedIn tokens expire
3. **Use HTTPS in production** - Secure your endpoints
4. **Validate input** - All user input is validated
5. **Rate limiting** - Be mindful of LinkedIn API limits

## Troubleshooting

### "No access token available"
- Make sure you've authenticated via `/linkedin/auth` first
- Or provide `access_token` in your request body

### "Failed to fetch Kubernetes information"
- Check your internet connection
- GitHub API might be rate-limited (60 requests/hour without auth)

### "Post creation failed"
- Verify your LinkedIn app has the correct permissions
- Check if your access token is still valid
- Ensure your LinkedIn app is approved for posting

## Contributing

Feel free to extend this project with:
- More post templates
- Additional Kubernetes features
- Image generation for posts
- Analytics tracking
- Multi-language support

## License

This project is open source and available for educational purposes.

## Author

Developed by Prakash Kumar
Enhanced with LinkedIn integration and Kubernetes feature tracking
