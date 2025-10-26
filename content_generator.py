"""
Content Generator for LinkedIn Posts
Creates engaging posts about Kubernetes features
"""
import random
from datetime import datetime

class ContentGenerator:
    def __init__(self):
        self.hashtags = [
            '#Kubernetes', '#K8s', '#CloudNative', '#DevOps', 
            '#ContainerOrchestration', '#CloudComputing', '#Docker',
            '#Microservices', '#Infrastructure', '#SRE', '#Platform Engineering'
        ]
        
        self.emojis = {
            'rocket': '🚀',
            'star': '⭐',
            'fire': '🔥',
            'chart': '📊',
            'gear': '⚙️',
            'lock': '🔒',
            'cloud': '☁️',
            'container': '📦',
            'network': '🌐',
            'check': '✅',
            'bulb': '💡',
            'trophy': '🏆'
        }
    
    def generate_release_post(self, version, features, url):
        """
        Generate a LinkedIn post for a new Kubernetes release
        """
        intro_templates = [
            f"{self.emojis['rocket']} Exciting News! Kubernetes {version} is here!",
            f"{self.emojis['fire']} New Release Alert: Kubernetes {version} has landed!",
            f"{self.emojis['star']} Kubernetes {version} is now available!",
            f"{self.emojis['trophy']} Big update! Kubernetes {version} released!"
        ]
        
        intro = random.choice(intro_templates)
        
        # Build feature list
        feature_text = "\n\nKey Highlights:\n"
        for i, feature in enumerate(features[:5], 1):
            feature_text += f"{self.emojis['check']} {feature}\n"
        
        # Add call to action
        cta = f"\n{self.emojis['bulb']} Stay ahead in the cloud-native ecosystem!\n"
        cta += f"\n{self.emojis['network']} Learn more: {url}\n"
        
        # Add hashtags
        selected_hashtags = ' '.join(random.sample(self.hashtags, 5))
        
        post = f"{intro}{feature_text}{cta}\n{selected_hashtags}"
        
        return post
    
    def generate_feature_spotlight_post(self, feature_data):
        """
        Generate a post highlighting a specific Kubernetes feature
        """
        name = feature_data.get('name')
        description = feature_data.get('description')
        category = feature_data.get('category')
        
        emoji_map = {
            'Reliability': self.emojis['check'],
            'Scalability': self.emojis['chart'],
            'Networking': self.emojis['network'],
            'Deployment': self.emojis['rocket'],
            'Security': self.emojis['lock'],
            'Storage': self.emojis['container'],
            'Workloads': self.emojis['gear'],
            'Extensibility': self.emojis['star'],
            'Resource Management': self.emojis['chart'],
            'Organization': self.emojis['cloud']
        }
        
        category_emoji = emoji_map.get(category, self.emojis['bulb'])
        
        intro_templates = [
            f"{category_emoji} Kubernetes Feature Spotlight: {name}",
            f"{self.emojis['star']} Deep Dive: {name} in Kubernetes",
            f"{self.emojis['bulb']} Understanding Kubernetes: {name}",
            f"{category_emoji} Master Kubernetes: {name}"
        ]
        
        intro = random.choice(intro_templates)
        
        post = f"{intro}\n\n"
        post += f"Category: {category}\n\n"
        post += f"{description}\n\n"
        post += f"{self.emojis['rocket']} Why it matters:\n"
        post += f"This feature is essential for building robust, scalable cloud-native applications.\n\n"
        
        # Add hashtags
        selected_hashtags = ' '.join(random.sample(self.hashtags, 6))
        post += f"\n{selected_hashtags}"
        
        return post
    
    def generate_tips_post(self, features_list):
        """
        Generate a tips and tricks post about Kubernetes
        """
        intro = f"{self.emojis['bulb']} Kubernetes Pro Tips {self.emojis['rocket']}\n\n"
        intro += "Here are some powerful Kubernetes features you should be leveraging:\n\n"
        
        tips = ""
        for i, feature in enumerate(features_list[:5], 1):
            name = feature.get('name')
            category = feature.get('category')
            tips += f"{i}. {name} ({category})\n"
        
        outro = f"\n{self.emojis['fire']} Which one are you using in production?\n"
        outro += f"Drop a comment below! {self.emojis['chart']}\n\n"
        
        # Add hashtags
        selected_hashtags = ' '.join(random.sample(self.hashtags, 5))
        
        post = f"{intro}{tips}{outro}{selected_hashtags}"
        
        return post
    
    def generate_comparison_post(self, feature1, feature2):
        """
        Generate a comparison post between two Kubernetes features
        """
        intro = f"{self.emojis['chart']} Kubernetes Feature Comparison\n\n"
        
        post = intro
        post += f"{self.emojis['star']} {feature1['name']} vs {feature2['name']}\n\n"
        post += f"1️⃣ {feature1['name']} ({feature1['category']}):\n"
        post += f"{feature1['description']}\n\n"
        post += f"2️⃣ {feature2['name']} ({feature2['category']}):\n"
        post += f"{feature2['description']}\n\n"
        post += f"{self.emojis['bulb']} Both features are crucial for different use cases in your Kubernetes journey!\n\n"
        
        # Add hashtags
        selected_hashtags = ' '.join(random.sample(self.hashtags, 5))
        post += selected_hashtags
        
        return post
    
    def generate_weekly_update_post(self, features_count, latest_version):
        """
        Generate a weekly Kubernetes update post
        """
        today = datetime.now().strftime("%B %d, %Y")
        
        intro = f"{self.emojis['fire']} Kubernetes Weekly Update - {today}\n\n"
        
        post = intro
        post += f"{self.emojis['rocket']} Latest Stable Version: {latest_version}\n"
        post += f"{self.emojis['star']} Total Core Features: {features_count}+\n"
        post += f"{self.emojis['cloud']} Active Community: Growing daily!\n\n"
        post += f"{self.emojis['bulb']} Why Kubernetes?\n"
        post += "• Automated deployment and scaling\n"
        post += "• Self-healing capabilities\n"
        post += "• Service discovery and load balancing\n"
        post += "• Storage orchestration\n"
        post += "• Secret and configuration management\n\n"
        post += f"{self.emojis['chart']} Are you leveraging Kubernetes in your infrastructure?\n\n"
        
        # Add hashtags
        selected_hashtags = ' '.join(random.sample(self.hashtags, 6))
        post += selected_hashtags
        
        return post
    
    def generate_custom_post(self, title, content, include_hashtags=True):
        """
        Generate a custom post with provided content
        """
        post = f"{self.emojis['star']} {title}\n\n{content}\n\n"
        
        if include_hashtags:
            selected_hashtags = ' '.join(random.sample(self.hashtags, 5))
            post += selected_hashtags
        
        return post
