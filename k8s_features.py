"""
Kubernetes Features Tracker
Fetches latest Kubernetes releases and features
"""
import requests
from datetime import datetime
from config import Config

class KubernetesFeatureTracker:
    def __init__(self):
        self.github_api = Config.K8S_GITHUB_API
        
    def get_latest_releases(self, count=5):
        """
        Fetch latest Kubernetes releases from GitHub
        """
        try:
            response = requests.get(f"{self.github_api}/releases?per_page={count}")
            response.raise_for_status()
            releases = response.json()
            
            formatted_releases = []
            for release in releases:
                formatted_releases.append({
                    'version': release.get('tag_name', 'Unknown'),
                    'name': release.get('name', 'Unknown'),
                    'published_at': release.get('published_at'),
                    'body': release.get('body', ''),
                    'url': release.get('html_url'),
                    'prerelease': release.get('prerelease', False)
                })
            
            return {
                'success': True,
                'releases': formatted_releases
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_latest_stable_release(self):
        """
        Get the latest stable (non-prerelease) Kubernetes version
        """
        try:
            response = requests.get(f"{self.github_api}/releases")
            response.raise_for_status()
            releases = response.json()
            
            # Find first non-prerelease
            for release in releases:
                if not release.get('prerelease', False):
                    return {
                        'success': True,
                        'release': {
                            'version': release.get('tag_name', 'Unknown'),
                            'name': release.get('name', 'Unknown'),
                            'published_at': release.get('published_at'),
                            'body': release.get('body', ''),
                            'url': release.get('html_url')
                        }
                    }
            
            return {
                'success': False,
                'error': 'No stable release found'
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def parse_release_features(self, release_body):
        """
        Parse release notes to extract key features
        """
        features = []
        
        # Common section headers in K8s release notes
        feature_indicators = [
            '## What\'s New',
            '## Major Themes',
            '## New Features',
            '## Features',
            '## Highlights',
            '### New Features',
            '### Features'
        ]
        
        lines = release_body.split('\n')
        in_feature_section = False
        current_feature = []
        
        for line in lines:
            # Check if we're entering a feature section
            if any(indicator in line for indicator in feature_indicators):
                in_feature_section = True
                continue
            
            # Check if we're leaving feature section (new major section)
            if line.startswith('## ') and in_feature_section and not any(indicator in line for indicator in feature_indicators):
                in_feature_section = False
                continue
            
            # Collect features
            if in_feature_section:
                if line.strip().startswith('- ') or line.strip().startswith('* '):
                    if current_feature:
                        features.append(' '.join(current_feature))
                    current_feature = [line.strip()[2:]]
                elif line.strip() and current_feature:
                    current_feature.append(line.strip())
                elif not line.strip() and current_feature:
                    features.append(' '.join(current_feature))
                    current_feature = []
        
        # Add last feature if exists
        if current_feature:
            features.append(' '.join(current_feature))
        
        return features[:10]  # Return top 10 features
    
    def get_kubernetes_news(self):
        """
        Get curated Kubernetes news and features
        """
        latest_release = self.get_latest_stable_release()
        
        if not latest_release['success']:
            return latest_release
        
        release = latest_release['release']
        features = self.parse_release_features(release['body'])
        
        return {
            'success': True,
            'version': release['version'],
            'name': release['name'],
            'published_at': release['published_at'],
            'url': release['url'],
            'features': features,
            'full_notes': release['body']
        }
    
    def get_unique_k8s_features(self):
        """
        Get unique and notable Kubernetes features with descriptions
        """
        # Curated list of unique Kubernetes features and capabilities
        unique_features = [
            {
                'name': 'Self-Healing',
                'description': 'Kubernetes automatically restarts failed containers, replaces and reschedules containers when nodes die, and kills containers that don\'t respond to health checks.',
                'category': 'Reliability'
            },
            {
                'name': 'Horizontal Pod Autoscaling',
                'description': 'Automatically scales the number of pods based on CPU utilization, memory usage, or custom metrics.',
                'category': 'Scalability'
            },
            {
                'name': 'Service Discovery and Load Balancing',
                'description': 'Kubernetes gives pods their own IP addresses and a single DNS name for a set of pods, and can load-balance across them.',
                'category': 'Networking'
            },
            {
                'name': 'Automated Rollouts and Rollbacks',
                'description': 'Kubernetes progressively rolls out changes to your application or its configuration while monitoring application health.',
                'category': 'Deployment'
            },
            {
                'name': 'Secret and Configuration Management',
                'description': 'Deploy and update secrets and application configuration without rebuilding container images.',
                'category': 'Security'
            },
            {
                'name': 'Storage Orchestration',
                'description': 'Automatically mount storage systems of your choice, whether from local storage, public cloud providers, or network storage systems.',
                'category': 'Storage'
            },
            {
                'name': 'Batch Execution',
                'description': 'Manage batch and CI workloads, replacing containers that fail if desired.',
                'category': 'Workloads'
            },
            {
                'name': 'IPv4/IPv6 Dual-Stack',
                'description': 'Allocation of IPv4 and IPv6 addresses to Pods and Services.',
                'category': 'Networking'
            },
            {
                'name': 'Custom Resource Definitions (CRDs)',
                'description': 'Extend Kubernetes API with custom resources to manage application-specific objects.',
                'category': 'Extensibility'
            },
            {
                'name': 'StatefulSets',
                'description': 'Manage stateful applications with stable network identities and persistent storage.',
                'category': 'Workloads'
            },
            {
                'name': 'DaemonSets',
                'description': 'Ensure that all (or some) nodes run a copy of a pod, useful for node monitoring and logging.',
                'category': 'Workloads'
            },
            {
                'name': 'Network Policies',
                'description': 'Control traffic flow at the IP address or port level for pods.',
                'category': 'Security'
            },
            {
                'name': 'Resource Quotas',
                'description': 'Limit aggregate resource consumption per namespace.',
                'category': 'Resource Management'
            },
            {
                'name': 'Pod Security Standards',
                'description': 'Define security policies at different levels: privileged, baseline, and restricted.',
                'category': 'Security'
            },
            {
                'name': 'Multi-Tenancy Support',
                'description': 'Namespaces provide isolation for teams and projects within the same cluster.',
                'category': 'Organization'
            }
        ]
        
        return {
            'success': True,
            'features': unique_features,
            'count': len(unique_features)
        }
