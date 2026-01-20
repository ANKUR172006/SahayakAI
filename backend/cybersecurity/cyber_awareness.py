"""
Cyber Awareness and Digital Ethics Module
Provides education about responsible digital behavior and cyber law
"""

class CyberAwareness:
    """
    Educational module for cyber awareness and digital ethics
    Promotes responsible online behavior and peace
    """
    
    def __init__(self):
        self.tips = {
            'general': [
                {
                    "title": "Think Before You Post",
                    "content": "Before sharing anything online, ask yourself: 'Is this true, helpful, inspiring, necessary, and kind?' This promotes a peaceful digital environment."
                },
                {
                    "title": "Protect Your Privacy",
                    "content": "Never share personal information like passwords, social security numbers, or bank details online. Legitimate organizations won't ask for these via messages."
                },
                {
                    "title": "Verify Before You Trust",
                    "content": "Always verify the identity of people or organizations contacting you. Use official channels to confirm requests."
                },
                {
                    "title": "Respect Digital Boundaries",
                    "content": "Respect others' privacy and boundaries online. Don't share others' information without permission."
                },
                {
                    "title": "Report Cyberbullying",
                    "content": "If you witness or experience cyberbullying, report it to platform moderators and seek support. You're not alone."
                }
            ],
            'phishing': [
                {
                    "title": "Recognize Phishing Attempts",
                    "content": "Phishing messages often create urgency, ask for personal information, or contain suspicious links. Legitimate organizations won't pressure you."
                },
                {
                    "title": "Check the Sender",
                    "content": "Verify email addresses and message sources. Phishers often use similar-looking addresses to trick you."
                },
                {
                    "title": "Hover Before You Click",
                    "content": "Hover over links to see the actual destination URL. If it looks suspicious, don't click."
                }
            ],
            'cyberbullying': [
                {
                    "title": "What is Cyberbullying?",
                    "content": "Cyberbullying includes harassment, threats, spreading rumors, or posting hurtful content online. It's harmful and often illegal."
                },
                {
                    "title": "If You're Being Bullied",
                    "content": "Don't respond to bullies. Save evidence, block the person, report to platform moderators, and seek support from trusted friends or adults."
                },
                {
                    "title": "Be an Upstander",
                    "content": "If you see cyberbullying, support the victim, report the behavior, and promote kindness. Stand up for peace online."
                },
                {
                    "title": "Legal Consequences",
                    "content": "Cyberbullying can have serious legal consequences including harassment charges, defamation, and in some cases, criminal penalties."
                }
            ],
            'privacy': [
                {
                    "title": "Strong Passwords",
                    "content": "Use unique, strong passwords for each account. Consider using a password manager to keep them secure."
                },
                {
                    "title": "Two-Factor Authentication",
                    "content": "Enable two-factor authentication (2FA) on important accounts for an extra layer of security."
                },
                {
                    "title": "Review Privacy Settings",
                    "content": "Regularly review and update your privacy settings on social media and other platforms to control who can see your information."
                }
            ],
            'digital_ethics': [
                {
                    "title": "Digital Citizenship",
                    "content": "Being a good digital citizen means using technology responsibly, respecting others, and contributing positively to online communities."
                },
                {
                    "title": "Respect Intellectual Property",
                    "content": "Respect copyrights and intellectual property. Don't share copyrighted content without permission."
                },
                {
                    "title": "Combat Misinformation",
                    "content": "Verify information before sharing. Spreading false information can harm others and undermine trust."
                },
                {
                    "title": "Promote Peace Online",
                    "content": "Use your online presence to promote understanding, empathy, and peace. Your words have power."
                }
            ]
        }
    
    def get_tips(self, topic: str = 'general') -> Dict:
        """
        Get cyber awareness tips for a specific topic
        """
        topic_lower = topic.lower()
        
        if topic_lower in self.tips:
            return {
                "topic": topic_lower,
                "tips": self.tips[topic_lower]
            }
        else:
            return {
                "topic": "general",
                "tips": self.tips['general']
            }
