from flask import Flask, jsonify, request, redirect, session
import requests
import argparse
import random
from config import Config
from linkedin_integration import LinkedInIntegration
from k8s_features import KubernetesFeatureTracker
from content_generator import ContentGenerator

app = Flask(__name__)
app.config['SECRET_KEY'] = Config.SECRET_KEY

# Initialize components
linkedin = LinkedInIntegration()
k8s_tracker = KubernetesFeatureTracker()
content_gen = ContentGenerator()

@app.route('/ping', methods=['GET'])
def ping():
    return "Hi, This code is develop by Prakash Kumar: 1", 200

@app.route('/', methods=['GET'])
def home():
    """Home endpoint with API documentation"""
    return jsonify({
        'message': 'Kubernetes LinkedIn Integration API',
        'endpoints': {
            '/ping': 'Health check endpoint',
            '/linkedin/auth': 'Start LinkedIn OAuth flow',
            '/linkedin/callback': 'OAuth callback endpoint',
            '/linkedin/set-token': 'Manually set access token (POST)',
            '/k8s/releases': 'Get latest Kubernetes releases',
            '/k8s/latest': 'Get latest stable Kubernetes release',
            '/k8s/features': 'Get unique Kubernetes features',
            '/linkedin/post-release': 'Post latest K8s release to LinkedIn',
            '/linkedin/post-feature': 'Post random K8s feature spotlight',
            '/linkedin/post-tips': 'Post K8s tips and tricks',
            '/linkedin/post-weekly': 'Post weekly K8s update',
            '/linkedin/post-custom': 'Post custom content (POST with title and content)'
        }
    }), 200

# LinkedIn OAuth endpoints
@app.route('/linkedin/auth', methods=['GET'])
def linkedin_auth():
    """Initiate LinkedIn OAuth flow"""
    auth_url = linkedin.get_authorization_url()
    return jsonify({
        'success': True,
        'auth_url': auth_url,
        'message': 'Visit the auth_url to authorize the application'
    }), 200

@app.route('/linkedin/callback', methods=['GET'])
def linkedin_callback():
    """Handle LinkedIn OAuth callback"""
    code = request.args.get('code')
    error = request.args.get('error')
    
    if error:
        return jsonify({
            'success': False,
            'error': error
        }), 400
    
    if not code:
        return jsonify({
            'success': False,
            'error': 'No authorization code received'
        }), 400
    
    result = linkedin.exchange_code_for_token(code)
    
    if result['success']:
        session['access_token'] = result['access_token']
        return jsonify({
            'success': True,
            'message': 'Successfully authenticated with LinkedIn',
            'access_token': result['access_token'],
            'expires_in': result['expires_in']
        }), 200
    else:
        return jsonify(result), 400

@app.route('/linkedin/set-token', methods=['POST'])
def set_linkedin_token():
    """Manually set LinkedIn access token"""
    data = request.get_json()
    token = data.get('access_token')
    
    if not token:
        return jsonify({
            'success': False,
            'error': 'access_token is required'
        }), 400
    
    linkedin.set_access_token(token)
    session['access_token'] = token
    
    return jsonify({
        'success': True,
        'message': 'Access token set successfully'
    }), 200

# Kubernetes endpoints
@app.route('/k8s/releases', methods=['GET'])
def get_k8s_releases():
    """Get latest Kubernetes releases"""
    count = request.args.get('count', 5, type=int)
    result = k8s_tracker.get_latest_releases(count)
    return jsonify(result), 200 if result['success'] else 500

@app.route('/k8s/latest', methods=['GET'])
def get_latest_k8s():
    """Get latest stable Kubernetes release"""
    result = k8s_tracker.get_latest_stable_release()
    return jsonify(result), 200 if result['success'] else 500

@app.route('/k8s/features', methods=['GET'])
def get_k8s_features():
    """Get unique Kubernetes features"""
    result = k8s_tracker.get_unique_k8s_features()
    return jsonify(result), 200 if result['success'] else 500

@app.route('/k8s/news', methods=['GET'])
def get_k8s_news():
    """Get Kubernetes news with parsed features"""
    result = k8s_tracker.get_kubernetes_news()
    return jsonify(result), 200 if result['success'] else 500

# LinkedIn posting endpoints
@app.route('/linkedin/post-release', methods=['POST'])
def post_k8s_release():
    """Post latest Kubernetes release to LinkedIn"""
    # Check for access token
    token = session.get('access_token') or request.json.get('access_token') if request.json else None
    
    if not token:
        return jsonify({
            'success': False,
            'error': 'No access token available. Please authenticate first or provide access_token in request body.'
        }), 401
    
    linkedin.set_access_token(token)
    
    # Get latest K8s news
    k8s_news = k8s_tracker.get_kubernetes_news()
    
    if not k8s_news['success']:
        return jsonify(k8s_news), 500
    
    # Generate post content
    post_content = content_gen.generate_release_post(
        k8s_news['version'],
        k8s_news['features'],
        k8s_news['url']
    )
    
    # Post to LinkedIn
    result = linkedin.create_text_post(post_content)
    
    if result['success']:
        result['post_content'] = post_content
    
    return jsonify(result), 200 if result['success'] else 500

@app.route('/linkedin/post-feature', methods=['POST'])
def post_k8s_feature():
    """Post a random Kubernetes feature spotlight to LinkedIn"""
    # Check for access token
    token = session.get('access_token') or request.json.get('access_token') if request.json else None
    
    if not token:
        return jsonify({
            'success': False,
            'error': 'No access token available. Please authenticate first or provide access_token in request body.'
        }), 401
    
    linkedin.set_access_token(token)
    
    # Get K8s features
    features_result = k8s_tracker.get_unique_k8s_features()
    
    if not features_result['success']:
        return jsonify(features_result), 500
    
    # Select a random feature
    feature = random.choice(features_result['features'])
    
    # Generate post content
    post_content = content_gen.generate_feature_spotlight_post(feature)
    
    # Post to LinkedIn
    result = linkedin.create_text_post(post_content)
    
    if result['success']:
        result['post_content'] = post_content
        result['featured'] = feature
    
    return jsonify(result), 200 if result['success'] else 500

@app.route('/linkedin/post-tips', methods=['POST'])
def post_k8s_tips():
    """Post Kubernetes tips and tricks to LinkedIn"""
    # Check for access token
    token = session.get('access_token') or request.json.get('access_token') if request.json else None
    
    if not token:
        return jsonify({
            'success': False,
            'error': 'No access token available. Please authenticate first or provide access_token in request body.'
        }), 401
    
    linkedin.set_access_token(token)
    
    # Get K8s features
    features_result = k8s_tracker.get_unique_k8s_features()
    
    if not features_result['success']:
        return jsonify(features_result), 500
    
    # Generate post content
    post_content = content_gen.generate_tips_post(features_result['features'])
    
    # Post to LinkedIn
    result = linkedin.create_text_post(post_content)
    
    if result['success']:
        result['post_content'] = post_content
    
    return jsonify(result), 200 if result['success'] else 500

@app.route('/linkedin/post-weekly', methods=['POST'])
def post_weekly_update():
    """Post weekly Kubernetes update to LinkedIn"""
    # Check for access token
    token = session.get('access_token') or request.json.get('access_token') if request.json else None
    
    if not token:
        return jsonify({
            'success': False,
            'error': 'No access token available. Please authenticate first or provide access_token in request body.'
        }), 401
    
    linkedin.set_access_token(token)
    
    # Get K8s info
    features_result = k8s_tracker.get_unique_k8s_features()
    latest_release = k8s_tracker.get_latest_stable_release()
    
    if not features_result['success'] or not latest_release['success']:
        return jsonify({
            'success': False,
            'error': 'Failed to fetch Kubernetes information'
        }), 500
    
    # Generate post content
    post_content = content_gen.generate_weekly_update_post(
        features_result['count'],
        latest_release['release']['version']
    )
    
    # Post to LinkedIn
    result = linkedin.create_text_post(post_content)
    
    if result['success']:
        result['post_content'] = post_content
    
    return jsonify(result), 200 if result['success'] else 500

@app.route('/linkedin/post-custom', methods=['POST'])
def post_custom():
    """Post custom content to LinkedIn"""
    data = request.get_json()
    
    if not data:
        return jsonify({
            'success': False,
            'error': 'Request body is required'
        }), 400
    
    # Check for access token
    token = session.get('access_token') or data.get('access_token')
    
    if not token:
        return jsonify({
            'success': False,
            'error': 'No access token available. Please authenticate first or provide access_token in request body.'
        }), 401
    
    linkedin.set_access_token(token)
    
    title = data.get('title', 'Kubernetes Update')
    content = data.get('content')
    
    if not content:
        return jsonify({
            'success': False,
            'error': 'content is required'
        }), 400
    
    # Generate post content
    post_content = content_gen.generate_custom_post(title, content)
    
    # Post to LinkedIn
    result = linkedin.create_text_post(post_content)
    
    if result['success']:
        result['post_content'] = post_content
    
    return jsonify(result), 200 if result['success'] else 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
