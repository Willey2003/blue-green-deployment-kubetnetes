"""
Simple test to verify module structure and syntax
"""

def test_imports():
    """Test that all modules can be imported"""
    print("Testing module imports...")
    
    try:
        import config
        print("✅ config.py imported successfully")
    except Exception as e:
        print(f"❌ config.py import failed: {e}")
        return False
    
    try:
        import linkedin_integration
        print("✅ linkedin_integration.py imported successfully")
    except Exception as e:
        print(f"❌ linkedin_integration.py import failed: {e}")
        return False
    
    try:
        import k8s_features
        print("✅ k8s_features.py imported successfully")
    except Exception as e:
        print(f"❌ k8s_features.py import failed: {e}")
        return False
    
    try:
        import content_generator
        print("✅ content_generator.py imported successfully")
    except Exception as e:
        print(f"❌ content_generator.py import failed: {e}")
        return False
    
    return True

def test_classes():
    """Test that classes can be instantiated"""
    print("\nTesting class instantiation...")
    
    try:
        from linkedin_integration import LinkedInIntegration
        linkedin = LinkedInIntegration()
        print("✅ LinkedInIntegration class instantiated")
    except Exception as e:
        print(f"❌ LinkedInIntegration instantiation failed: {e}")
        return False
    
    try:
        from k8s_features import KubernetesFeatureTracker
        tracker = KubernetesFeatureTracker()
        print("✅ KubernetesFeatureTracker class instantiated")
    except Exception as e:
        print(f"❌ KubernetesFeatureTracker instantiation failed: {e}")
        return False
    
    try:
        from content_generator import ContentGenerator
        generator = ContentGenerator()
        print("✅ ContentGenerator class instantiated")
    except Exception as e:
        print(f"❌ ContentGenerator instantiation failed: {e}")
        return False
    
    return True

def test_content_generator_offline():
    """Test content generator without external dependencies"""
    print("\nTesting content generator (offline mode)...")
    
    try:
        from content_generator import ContentGenerator
        generator = ContentGenerator()
        
        # Test feature spotlight
        sample_feature = {
            'name': 'Self-Healing',
            'description': 'Kubernetes automatically restarts failed containers',
            'category': 'Reliability'
        }
        
        post = generator.generate_feature_spotlight_post(sample_feature)
        print("✅ Feature spotlight post generated")
        print(f"   Post length: {len(post)} characters")
        
        # Test custom post
        custom = generator.generate_custom_post(
            "Test Title",
            "Test content for Kubernetes"
        )
        print("✅ Custom post generated")
        print(f"   Post length: {len(custom)} characters")
        
        return True
    except Exception as e:
        print(f"❌ Content generation failed: {e}")
        return False

def main():
    print("="*80)
    print("  LINKEDIN INTEGRATION - SIMPLE TEST SUITE")
    print("="*80 + "\n")
    
    all_passed = True
    
    if not test_imports():
        all_passed = False
    
    if not test_classes():
        all_passed = False
    
    if not test_content_generator_offline():
        all_passed = False
    
    print("\n" + "="*80)
    if all_passed:
        print("  ✅ ALL TESTS PASSED")
        print("\n  The integration is ready to use!")
        print("  Note: Install 'requests' package to enable API functionality")
        print("  Run: pip3 install -r requirements.txt")
    else:
        print("  ❌ SOME TESTS FAILED")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
