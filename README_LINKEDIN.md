# 🚀 Kubernetes LinkedIn Integration

> Automatically post Kubernetes updates, features, and news to your LinkedIn profile

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![LinkedIn API](https://img.shields.io/badge/LinkedIn-API%20v2-0077B5.svg)](https://docs.microsoft.com/en-us/linkedin/)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Quick Start](#quick-start)
- [API Endpoints](#api-endpoints)
- [Usage Examples](#usage-examples)
- [Documentation](#documentation)
- [Project Structure](#project-structure)
- [Contributing](#contributing)

## 🎯 Overview

This project extends a Kubernetes Blue-Green deployment demo with a powerful LinkedIn integration that:

- 🔐 Authenticates with LinkedIn using OAuth 2.0
- 📡 Fetches latest Kubernetes releases from GitHub
- 📝 Generates engaging LinkedIn posts automatically
- 🎨 Creates 5 different types of professional content
- 🤖 Supports automation via cron jobs, CI/CD, or Docker
- 📊 Tracks 15+ unique Kubernetes features

## ✨ Features

### LinkedIn Integration
- ✅ OAuth 2.0 authentication flow
- ✅ Automatic post creation and publishing
- ✅ Token management and session handling
- ✅ Comprehensive error handling

### Kubernetes Tracking
- ✅ Real-time release monitoring via GitHub API
- ✅ Automatic release notes parsing
- ✅ Curated database of 15+ K8s features
- ✅ Feature categorization (Reliability, Security, Networking, etc.)

### Content Generation
- ✅ **Release Announcements** - Latest K8s versions with highlights
- ✅ **Feature Spotlights** - Deep dives into specific features
- ✅ **Tips & Tricks** - Pro tips for K8s users
- ✅ **Weekly Updates** - Comprehensive weekly summaries
- ✅ **Custom Posts** - Flexible custom content

### API
- ✅ 13 RESTful endpoints
- ✅ JSON request/response format
- ✅ Session-based authentication
- ✅ Comprehensive error messages

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip3 install -r requirements.txt
```

### 2. Get LinkedIn API Credentials

1. Visit [LinkedIn Developers](https://www.linkedin.com/developers/apps)
2. Create a new app
3. Add products: "Sign In with LinkedIn" and "Share on LinkedIn"
4. Set redirect URL: `http://localhost:5000/linkedin/callback`
5. Copy your Client ID and Client Secret

### 3. Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your credentials
export LINKEDIN_CLIENT_ID="your_client_id"
export LINKEDIN_CLIENT_SECRET="your_client_secret"
export LINKEDIN_REDIRECT_URI="http://localhost:5000/linkedin/callback"
```

### 4. Run the Application

```bash
python3 app.py
```

The server starts at `http://localhost:5000`

### 5. Authenticate & Post

```bash
# Step 1: Get authorization URL
curl http://localhost:5000/linkedin/auth

# Step 2: Visit the auth_url in your browser and authorize

# Step 3: Post to LinkedIn
curl -X POST http://localhost:5000/linkedin/post-release \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_ACCESS_TOKEN"}'
```

## 📡 API Endpoints

### General
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API documentation |
| GET | `/ping` | Health check |

### LinkedIn Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/linkedin/auth` | Start OAuth flow |
| GET | `/linkedin/callback` | OAuth callback |
| POST | `/linkedin/set-token` | Set access token |

### Kubernetes Information
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/k8s/releases` | Get latest releases |
| GET | `/k8s/latest` | Get latest stable release |
| GET | `/k8s/features` | Get unique features |
| GET | `/k8s/news` | Get news with features |

### LinkedIn Posting
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/linkedin/post-release` | Post latest K8s release |
| POST | `/linkedin/post-feature` | Post feature spotlight |
| POST | `/linkedin/post-tips` | Post tips & tricks |
| POST | `/linkedin/post-weekly` | Post weekly update |
| POST | `/linkedin/post-custom` | Post custom content |

## 💡 Usage Examples

### Get Kubernetes Features (No Auth Required)

```bash
curl http://localhost:5000/k8s/features | jq
```

### Post Latest Kubernetes Release

```bash
curl -X POST http://localhost:5000/linkedin/post-release \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_TOKEN"}'
```

### Post Feature Spotlight

```bash
curl -X POST http://localhost:5000/linkedin/post-feature \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_TOKEN"}'
```

### Post Custom Content

```bash
curl -X POST http://localhost:5000/linkedin/post-custom \
  -H "Content-Type: application/json" \
  -d '{
    "access_token": "YOUR_TOKEN",
    "title": "Kubernetes Best Practices",
    "content": "Here are 5 essential practices..."
  }'
```

## 📚 Documentation

- **[LINKEDIN_INTEGRATION_GUIDE.md](LINKEDIN_INTEGRATION_GUIDE.md)** - Complete setup guide
- **[USAGE_EXAMPLES.md](USAGE_EXAMPLES.md)** - Detailed examples and automation
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Technical overview
- **[.env.example](.env.example)** - Environment variables template

## 📁 Project Structure

```
/vercel/sandbox/
├── 🐍 Python Modules
│   ├── app.py                      # Main Flask application
│   ├── config.py                   # Configuration management
│   ├── linkedin_integration.py     # LinkedIn API wrapper
│   ├── k8s_features.py            # Kubernetes tracker
│   └── content_generator.py       # Content generator
│
├── 📝 Documentation
│   ├── LINKEDIN_INTEGRATION_GUIDE.md
│   ├── USAGE_EXAMPLES.md
│   ├── PROJECT_SUMMARY.md
│   └── README_LINKEDIN.md (this file)
│
├── 🧪 Testing
│   ├── test_integration.py        # Full integration tests
│   └── test_simple.py             # Simple syntax tests
│
├── ⚙️ Configuration
│   ├── requirements.txt           # Python dependencies
│   └── .env.example              # Environment template
│
└── 🐳 Kubernetes/Docker (Original)
    ├── blue-1.yaml
    ├── green-2.yaml
    ├── service-1.yaml
    ├── service-2.yaml
    └── Dockerfile
```

## 🎨 Sample Generated Post

```
🚀 Exciting News! Kubernetes v1.28.0 is here!

Key Highlights:
✅ Enhanced security with Pod Security Standards
✅ Improved autoscaling capabilities
✅ Better resource management
✅ New networking features
✅ Performance optimizations

💡 Stay ahead in the cloud-native ecosystem!

🌐 Learn more: https://github.com/kubernetes/kubernetes/releases/tag/v1.28.0

#Kubernetes #K8s #CloudNative #DevOps #ContainerOrchestration
```

## 🔄 Automation

### Cron Jobs

```bash
# Post weekly update every Monday at 9 AM
0 9 * * 1 curl -X POST http://localhost:5000/linkedin/post-weekly \
  -H "Content-Type: application/json" \
  -d '{"access_token": "YOUR_TOKEN"}'
```

### GitHub Actions

```yaml
name: Post to LinkedIn
on:
  schedule:
    - cron: '0 9 * * 1'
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

### Docker

```bash
docker-compose up -d
```

## 🧪 Testing

```bash
# Syntax validation
python3 -m py_compile *.py

# Simple tests (no dependencies)
python3 test_simple.py

# Full integration tests (requires dependencies)
python3 test_integration.py
```

## 🔐 Security

- ✅ OAuth 2.0 authentication
- ✅ Environment variable configuration
- ✅ No hardcoded credentials
- ✅ Session management
- ✅ Input validation
- ✅ Error handling

## 📊 Kubernetes Features Tracked

1. Self-Healing
2. Horizontal Pod Autoscaling
3. Service Discovery & Load Balancing
4. Automated Rollouts & Rollbacks
5. Secret & Configuration Management
6. Storage Orchestration
7. Batch Execution
8. IPv4/IPv6 Dual-Stack
9. Custom Resource Definitions
10. StatefulSets
11. DaemonSets
12. Network Policies
13. Resource Quotas
14. Pod Security Standards
15. Multi-Tenancy Support

## 🤝 Contributing

Contributions welcome! Feel free to:
- Add more Kubernetes features
- Create new post templates
- Improve content generation
- Add integrations
- Enhance documentation

## 📝 License

Open source - free to use and modify

## 👨‍💻 Authors

- **Original Project**: Prakash Kumar (Blue-Green Deployment)
- **LinkedIn Integration**: Enhanced with K8s tracking and automation

## 🆘 Troubleshooting

### "No access token available"
- Complete OAuth flow first or provide token in request body

### "Failed to fetch Kubernetes information"
- Check internet connection
- GitHub API rate limits (60/hour without auth)

### "Post creation failed"
- Verify LinkedIn app permissions
- Check token validity
- Review LinkedIn API rate limits

### Module not found
```bash
pip3 install -r requirements.txt
```

## 📞 Support

1. Check documentation files
2. Run `python3 test_simple.py` for diagnostics
3. Review error logs
4. Verify API credentials

## 🎉 Success Checklist

- [ ] Dependencies installed
- [ ] LinkedIn credentials configured
- [ ] Application running
- [ ] OAuth authentication completed
- [ ] First post successful
- [ ] Automation configured (optional)

---

**Ready to get started?** Check out [LINKEDIN_INTEGRATION_GUIDE.md](LINKEDIN_INTEGRATION_GUIDE.md) for detailed instructions!

**Need examples?** See [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) for comprehensive usage scenarios!

**Want technical details?** Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for architecture and implementation details!
