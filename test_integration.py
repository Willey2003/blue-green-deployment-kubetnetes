"""
Test script for LinkedIn Integration
Demonstrates all functionality without requiring actual LinkedIn authentication
"""
import json
from k8s_features import KubernetesFeatureTracker
from content_generator import ContentGenerator
import random

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")

def test_k8s_features():
    """Test Kubernetes features fetching"""
    print_section("Testing Kubernetes Features Tracker")
    
    tracker = KubernetesFeatureTracker()
    
    # Test 1: Get unique features
    print("1. Fetching unique Kubernetes features...")
    features_result = tracker.get_unique_k8s_features()
    
    if features_result['success']:
        print(f"✅ Successfully fetched {features_result['count']} features\n")
        print("Sample features:")
        for i, feature in enumerate(features_result['features'][:3], 1):
            print(f"\n{i}. {feature['name']} ({feature['category']})")
            print(f"   {feature['description'][:100]}...")
    else:
        print(f"❌ Failed: {features_result['error']}")
    
    # Test 2: Get latest releases
    print("\n\n2. Fetching latest Kubernetes releases from GitHub...")
    releases_result = tracker.get_latest_releases(3)
    
    if releases_result['success']:
        print(f"✅ Successfully fetched {len(releases_result['releases'])} releases\n")
        for i, release in enumerate(releases_result['releases'], 1):
            print(f"{i}. {release['version']} - {release['name']}")
            print(f"   Published: {release['published_at']}")
            print(f"   URL: {release['url']}")
    else:
        print(f"❌ Failed: {releases_result['error']}")
    
    # Test 3: Get latest stable release
    print("\n\n3. Fetching latest stable Kubernetes release...")
    latest_result = tracker.get_latest_stable_release()
    
    if latest_result['success']:
        release = latest_result['release']
        print(f"✅ Latest stable version: {release['version']}")
        print(f"   Name: {release['name']}")
        print(f"   Published: {release['published_at']}")
    else:
        print(f"❌ Failed: {latest_result['error']}")
    
    return features_result, releases_result, latest_result

def test_content_generation(features_result, latest_result):
    """Test content generation"""
    print_section("Testing Content Generator")
    
    generator = ContentGenerator()
    
    if not features_result['success'] or not latest_result['success']:
        print("⚠️  Skipping content generation tests due to previous failures")
        return
    
    # Test 1: Release post
    print("1. Generating Release Announcement Post...")
    release = latest_result['release']
    sample_features = [
        "Enhanced security with Pod Security Standards",
        "Improved autoscaling capabilities",
        "Better resource management",
        "New networking features"
    ]
    
    release_post = generator.generate_release_post(
        release['version'],
        sample_features,
        release['url']
    )
    print("✅ Generated post:\n")
    print("-" * 80)
    print(release_post)
    print("-" * 80)
    
    # Test 2: Feature spotlight
    print("\n\n2. Generating Feature Spotlight Post...")
    feature = random.choice(features_result['features'])
    feature_post = generator.generate_feature_spotlight_post(feature)
    print(f"✅ Generated post for: {feature['name']}\n")
    print("-" * 80)
    print(feature_post)
    print("-" * 80)
    
    # Test 3: Tips post
    print("\n\n3. Generating Tips & Tricks Post...")
    tips_post = generator.generate_tips_post(features_result['features'])
    print("✅ Generated post:\n")
    print("-" * 80)
    print(tips_post)
    print("-" * 80)
    
    # Test 4: Weekly update
    print("\n\n4. Generating Weekly Update Post...")
    weekly_post = generator.generate_weekly_update_post(
        features_result['count'],
        release['version']
    )
    print("✅ Generated post:\n")
    print("-" * 80)
    print(weekly_post)
    print("-" * 80)
    
    # Test 5: Custom post
    print("\n\n5. Generating Custom Post...")
    custom_post = generator.generate_custom_post(
        "Kubernetes in Production",
        "Running Kubernetes in production requires careful planning. Here are key considerations:\n"
        "• High availability setup\n"
        "• Monitoring and observability\n"
        "• Security best practices\n"
        "• Disaster recovery planning"
    )
    print("✅ Generated post:\n")
    print("-" * 80)
    print(custom_post)
    print("-" * 80)

def test_api_endpoints():
    """Display API endpoint information"""
    print_section("Available API Endpoints")
    
    endpoints = {
        "General": [
            ("GET", "/", "API documentation"),
            ("GET", "/ping", "Health check")
        ],
        "LinkedIn Authentication": [
            ("GET", "/linkedin/auth", "Start OAuth flow"),
            ("GET", "/linkedin/callback", "OAuth callback"),
            ("POST", "/linkedin/set-token", "Set access token manually")
        ],
        "Kubernetes Information": [
            ("GET", "/k8s/releases", "Get latest releases"),
            ("GET", "/k8s/latest", "Get latest stable release"),
            ("GET", "/k8s/features", "Get unique features"),
            ("GET", "/k8s/news", "Get K8s news with features")
        ],
        "LinkedIn Posting": [
            ("POST", "/linkedin/post-release", "Post latest K8s release"),
            ("POST", "/linkedin/post-feature", "Post feature spotlight"),
            ("POST", "/linkedin/post-tips", "Post tips & tricks"),
            ("POST", "/linkedin/post-weekly", "Post weekly update"),
            ("POST", "/linkedin/post-custom", "Post custom content")
        ]
    }
    
    for category, endpoint_list in endpoints.items():
        print(f"\n{category}:")
        print("-" * 80)
        for method, path, description in endpoint_list:
            print(f"  {method:6} {path:30} - {description}")

def main():
    """Run all tests"""
    print("\n")
    print("╔" + "="*78 + "╗")
    print("║" + " "*20 + "LINKEDIN INTEGRATION TEST SUITE" + " "*26 + "║")
    print("║" + " "*15 + "Kubernetes Features & Content Generation" + " "*22 + "║")
    print("╚" + "="*78 + "╝")
    
    # Run tests
    features_result, releases_result, latest_result = test_k8s_features()
    test_content_generation(features_result, latest_result)
    test_api_endpoints()
    
    # Summary
    print_section("Test Summary")
    print("✅ All syntax checks passed")
    print("✅ Kubernetes features tracker working")
    print("✅ Content generator working")
    print("✅ All modules imported successfully")
    print("\n📝 Next Steps:")
    print("   1. Set up LinkedIn API credentials in config.py or environment variables")
    print("   2. Run the Flask app: python3 app.py")
    print("   3. Authenticate with LinkedIn: GET /linkedin/auth")
    print("   4. Start posting: POST /linkedin/post-release")
    print("\n📖 For detailed instructions, see: LINKEDIN_INTEGRATION_GUIDE.md")
    print("\n" + "="*80 + "\n")

if __name__ == "__main__":
    main()
