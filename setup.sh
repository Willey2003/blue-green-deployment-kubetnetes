#!/bin/bash

# LinkedIn Integration Setup Script
# This script helps you set up the LinkedIn integration for Kubernetes updates

set -e

echo "╔════════════════════════════════════════════════════════════════════════════╗"
echo "║                                                                            ║"
echo "║           LinkedIn Integration for Kubernetes Updates - Setup             ║"
echo "║                                                                            ║"
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""

# Check Python version
echo "🔍 Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✅ Found: $PYTHON_VERSION"
else
    echo "❌ Python 3 is not installed. Please install Python 3.x first."
    exit 1
fi

# Check pip
echo ""
echo "🔍 Checking pip installation..."
if command -v pip3 &> /dev/null; then
    PIP_VERSION=$(pip3 --version)
    echo "✅ Found: $PIP_VERSION"
else
    echo "❌ pip3 is not installed. Please install pip3 first."
    exit 1
fi

# Install dependencies
echo ""
echo "📦 Installing Python dependencies..."
if pip3 install -r requirements.txt; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Check if .env exists
echo ""
echo "⚙️  Checking configuration..."
if [ -f .env ]; then
    echo "✅ .env file found"
else
    echo "⚠️  .env file not found. Creating from template..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "✅ Created .env from template"
        echo ""
        echo "⚠️  IMPORTANT: Please edit .env and add your LinkedIn API credentials"
        echo "   Get credentials from: https://www.linkedin.com/developers/apps"
    else
        echo "❌ .env.example not found"
    fi
fi

# Validate Python syntax
echo ""
echo "🧪 Validating Python modules..."
MODULES=("app.py" "config.py" "linkedin_integration.py" "k8s_features.py" "content_generator.py")
ALL_VALID=true

for module in "${MODULES[@]}"; do
    if python3 -m py_compile "$module" 2>/dev/null; then
        echo "✅ $module - syntax valid"
    else
        echo "❌ $module - syntax error"
        ALL_VALID=false
    fi
done

if [ "$ALL_VALID" = false ]; then
    echo ""
    echo "❌ Some modules have syntax errors. Please fix them before running."
    exit 1
fi

# Run simple tests
echo ""
echo "🧪 Running simple tests..."
if python3 test_simple.py; then
    echo "✅ Simple tests passed"
else
    echo "⚠️  Some tests failed, but you can still proceed"
fi

# Summary
echo ""
echo "╔════════════════════════════════════════════════════════════════════════════╗"
echo "║                          Setup Complete! 🎉                                ║"
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""
echo "📋 Next Steps:"
echo ""
echo "1. Configure LinkedIn API credentials:"
echo "   Edit .env file with your Client ID and Client Secret"
echo "   Get them from: https://www.linkedin.com/developers/apps"
echo ""
echo "2. Start the application:"
echo "   python3 app.py"
echo ""
echo "3. Authenticate with LinkedIn:"
echo "   curl http://localhost:5000/linkedin/auth"
echo "   Visit the returned URL in your browser"
echo ""
echo "4. Start posting:"
echo "   curl -X POST http://localhost:5000/linkedin/post-release \\"
echo "     -H \"Content-Type: application/json\" \\"
echo "     -d '{\"access_token\": \"YOUR_TOKEN\"}'"
echo ""
echo "📖 Documentation:"
echo "   - LINKEDIN_INTEGRATION_GUIDE.md - Complete setup guide"
echo "   - USAGE_EXAMPLES.md - Usage examples and automation"
echo "   - PROJECT_SUMMARY.md - Technical overview"
echo "   - README_LINKEDIN.md - Quick reference"
echo ""
echo "🆘 Need help? Check the documentation files above!"
echo ""
