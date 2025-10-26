# 🚀 Getting Started - LinkedIn Integration for Kubernetes

Welcome! This guide will help you get up and running with the LinkedIn integration in just a few minutes.

## 📋 Prerequisites

Before you begin, make sure you have:

- ✅ Python 3.x installed
- ✅ pip3 installed
- ✅ A LinkedIn account
- ✅ Internet connection

## 🎯 Quick Start (5 Minutes)

### Step 1: Install Dependencies (1 minute)

```bash
# Option A: Use the setup script (recommended)
./setup.sh

# Option B: Manual installation
pip3 install -r requirements.txt
```

### Step 2: Get LinkedIn API Credentials (2 minutes)

1. Visit: https://www.linkedin.com/developers/apps
2. Click "Create app"
3. Fill in the required information:
   - App name: "Kubernetes Updates Bot"
   - LinkedIn Page: Select your page or create one
   - App logo: Upload any image
4. Click "Create app"
5. Go to "Products" tab and add:
   - "Sign In with LinkedIn"
   - "Share on LinkedIn"
6. Go to "Auth" tab:
   - Copy your **Client ID**
   - Copy your **Client Secret**
   - Add redirect URL: `http://localhost:5000/linkedin/callback`
7. Click "Update"

### Step 3: Configure the Application (1 minute)

```bash
# Copy the environment template
cp .env.example .env

# Edit .env with your credentials
nano .env  # or use your favorite editor
```

Update these values in `.env`:
```bash
LINKEDIN_CLIENT_ID=your_client_id_here
LINKEDIN_CLIENT_SECRET=your_client_secret_here
LINKEDIN_REDIRECT_URI=http://localhost:5000/linkedin/callback
SECRET_KEY=change-this-to-a-random-string
```

### Step 4: Start the Application (30 seconds)

```bash
python3 app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

### Step 5: Test It! (30 seconds)

Open a new terminal and run:

```bash
# Test the API
curl http://localhost:5000/

# Get Kubernetes features (no auth required)
curl http://localhost:5000/k8s/features
```

## 🔐 Authentication Flow

### Step 1: Get Authorization URL

```bash
curl http://localhost:5000/linkedin/auth
```

Response:
```json
{
  "success": true,
  "auth_url": "https://www.linkedin.com/oauth/v2/authorization?...",
  "message": "Visit the auth_url to authorize the application"
}
```

### Step 2: Authorize in Browser

1. Copy the `auth_url` from the response
2. Paste it in your browser
3. Click "Allow" to authorize the app
4. You'll be redirected back to the app
5. Copy the `access_token` from the response

### Step 3: Save Your Token

```bash
# Set the token for future requests
curl -X POST http://localhost:5000/linkedin/set-token \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN_HERE"}'
```

## 📝 Your First Post

Now let's create your first LinkedIn post about Kubernetes!

### Option 1: Post Latest Kubernetes Release

```bash
curl -X POST http://localhost:5000/linkedin/post-release \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'
```

### Option 2: Post a Feature Spotlight

```bash
curl -X POST http://localhost:5000/linkedin/post-feature \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'
```

### Option 3: Post Tips & Tricks

```bash
curl -X POST http://localhost:5000/linkedin/post-tips \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'
```

### Option 4: Post Weekly Update

```bash
curl -X POST http://localhost:5000/linkedin/post-weekly \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'
```

### Option 5: Post Custom Content

```bash
curl -X POST http://localhost:5000/linkedin/post-custom \
  -H "Content-Type: application/json" \
  -d '{
    "access_token": "YOUR_ACCESS_TOKEN",
    "title": "My First K8s Post",
    "content": "Just set up automated Kubernetes updates on LinkedIn! 🚀"
  }'
```

## 🎉 Success!

If you see a response like this, you're all set:

```json
{
  "success": true,
  "post_id": "urn:li:share:...",
  "message": "Post created successfully",
  "post_content": "🚀 Exciting News! Kubernetes v1.28.0 is here!..."
}
```

Check your LinkedIn profile - you should see your new post! 🎊

## 🔄 Automation (Optional)

Want to post automatically? Here are some options:

### Option 1: Cron Job (Linux/Mac)

```bash
# Edit crontab
crontab -e

# Add this line to post every Monday at 9 AM
0 9 * * 1 curl -X POST http://localhost:5000/linkedin/post-weekly -H "Content-Type: application/json" -d '{"access_token": "YOUR_TOKEN"}'
```

### Option 2: Python Script

Create `auto_post.py`:

```python
#!/usr/bin/env python3
import requests
import time

ACCESS_TOKEN = "your_token_here"
BASE_URL = "http://localhost:5000"

def post_weekly_update():
    response = requests.post(
        f"{BASE_URL}/linkedin/post-weekly",
        json={"access_token": ACCESS_TOKEN}
    )
    print(response.json())

if __name__ == "__main__":
    post_weekly_update()
```

Run it:
```bash
python3 auto_post.py
```

### Option 3: GitHub Actions

Create `.github/workflows/linkedin.yml`:

```yaml
name: Post to LinkedIn
on:
  schedule:
    - cron: '0 9 * * 1'  # Every Monday at 9 AM
jobs:
  post:
    runs-on: ubuntu-latest
    steps:
      - name: Post Weekly Update
        run: |
          curl -X POST ${{ secrets.API_URL }}/linkedin/post-weekly \
            -H "Content-Type: application/json" \
            -d '{"access_token": "${{ secrets.LINKEDIN_TOKEN }}"}'
```

## 🐛 Troubleshooting

### Problem: "Module not found" error

**Solution:**
```bash
pip3 install -r requirements.txt
```

### Problem: "No access token available"

**Solution:**
1. Complete the OAuth flow first
2. Or provide `access_token` in request body

### Problem: "Failed to fetch Kubernetes information"

**Solution:**
- Check your internet connection
- GitHub API has rate limits (60 requests/hour)
- Wait a few minutes and try again

### Problem: "Post creation failed"

**Solution:**
1. Verify your LinkedIn app has the correct permissions
2. Check if your access token is still valid
3. Make sure your app is approved for posting

### Problem: Port 5000 already in use

**Solution:**
```bash
# Find what's using port 5000
lsof -i :5000

# Kill the process
kill -9 <PID>

# Or use a different port
# Edit app.py and change the port number
```

## 📚 Next Steps

Now that you're up and running, explore these resources:

1. **[USAGE_EXAMPLES.md](USAGE_EXAMPLES.md)** - More examples and automation ideas
2. **[LINKEDIN_INTEGRATION_GUIDE.md](LINKEDIN_INTEGRATION_GUIDE.md)** - Complete feature guide
3. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Technical overview
4. **[ARCHITECTURE.md](ARCHITECTURE.md)** - System architecture details

## 💡 Tips for Success

### Content Strategy
- 📅 Post 1-3 times per week (don't spam!)
- 🎯 Mix different post types for variety
- 💬 Engage with comments on your posts
- 📊 Track which posts get the most engagement

### Best Practices
- ✅ Keep your access token secure
- ✅ Monitor LinkedIn API rate limits
- ✅ Test posts before automating
- ✅ Review generated content before posting
- ✅ Customize content to match your voice

### Engagement Ideas
- Ask questions in your posts
- Share your K8s experiences
- Tag relevant people/companies
- Use trending hashtags
- Share real-world use cases

## 🎨 Customization

Want to customize the posts? Edit these files:

### Change Post Templates
Edit `content_generator.py`:
```python
def generate_release_post(self, version, features, url):
    # Customize the intro
    intro = f"🎉 Big news! Kubernetes {version} just dropped!"
    # ... rest of the code
```

### Add More Kubernetes Features
Edit `k8s_features.py`:
```python
unique_features = [
    {
        'name': 'Your Feature',
        'description': 'Description here',
        'category': 'Category'
    },
    # ... add more
]
```

### Change Hashtags
Edit `content_generator.py`:
```python
self.hashtags = [
    '#Kubernetes', '#K8s', '#YourCustomTag'
]
```

## 🆘 Getting Help

If you're stuck:

1. **Check the docs** - Most questions are answered in the documentation
2. **Run tests** - `python3 test_simple.py` to diagnose issues
3. **Check logs** - Look at the Flask console output
4. **Verify credentials** - Make sure your LinkedIn API credentials are correct

## 🎊 You're Ready!

Congratulations! You now have a fully functional LinkedIn integration for Kubernetes updates.

**What you can do:**
- ✅ Post latest K8s releases automatically
- ✅ Share K8s features and tips
- ✅ Create custom content
- ✅ Automate your posting schedule
- ✅ Build your professional brand

**Happy posting! 🚀**

---

**Quick Reference:**

```bash
# Start app
python3 app.py

# Get auth URL
curl http://localhost:5000/linkedin/auth

# Post release
curl -X POST http://localhost:5000/linkedin/post-release \
  -H "Content-Type: application/json" \
  -d '{"access_token": "TOKEN"}'

# Get K8s features
curl http://localhost:5000/k8s/features
```

Need more help? Check out the other documentation files! 📖
