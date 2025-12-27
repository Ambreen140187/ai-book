from typing import Dict, Any, List, Optional
from pydantic import BaseModel
import asyncio
import uuid
from datetime import datetime
from .reading_context_service import ReadingContextService

class UserProfile(BaseModel):
    user_id: str
    name: Optional[str] = None
    email: Optional[str] = None
    preferences: Dict[str, Any] = {}
    reading_level: str = "intermediate"  # beginner, intermediate, advanced
    interests: List[str] = []
    learning_goals: List[str] = []
    preferred_formats: List[str] = []  # text, visual, audio, etc.
    accessibility_needs: List[str] = []
    created_at: float
    updated_at: float

class PersonalizationService:
    def __init__(self, reading_context_service: ReadingContextService):
        self.reading_context_service = reading_context_service
        # In a real implementation, this would connect to a database
        # For now, we'll use in-memory storage
        self.user_profiles: Dict[str, UserProfile] = {}

    async def create_user_profile(self, user_id: str, name: str = None, email: str = None) -> UserProfile:
        """
        Create a new user profile
        """
        profile = UserProfile(
            user_id=user_id,
            name=name,
            email=email,
            preferences={},
            reading_level="intermediate",
            interests=[],
            learning_goals=[],
            preferred_formats=["text"],
            accessibility_needs=[],
            created_at=datetime.now().timestamp(),
            updated_at=datetime.now().timestamp()
        )

        self.user_profiles[user_id] = profile
        return profile

    async def update_user_preferences(self, user_id: str, preferences: Dict[str, Any]) -> bool:
        """
        Update user preferences
        """
        if user_id not in self.user_profiles:
            return False

        profile = self.user_profiles[user_id]
        profile.preferences.update(preferences)
        profile.updated_at = datetime.now().timestamp()

        return True

    async def update_reading_level(self, user_id: str, level: str) -> bool:
        """
        Update user's reading/learning level
        """
        valid_levels = ["beginner", "intermediate", "advanced"]
        if user_id not in self.user_profiles or level not in valid_levels:
            return False

        self.user_profiles[user_id].reading_level = level
        self.user_profiles[user_id].updated_at = datetime.now().timestamp()
        return True

    async def add_user_interest(self, user_id: str, interest: str) -> bool:
        """
        Add an interest to the user's profile
        """
        if user_id not in self.user_profiles:
            return False

        if interest not in self.user_profiles[user_id].interests:
            self.user_profiles[user_id].interests.append(interest)
            self.user_profiles[user_id].updated_at = datetime.now().timestamp()

        return True

    async def get_user_profile(self, user_id: str) -> Optional[UserProfile]:
        """
        Get user profile
        """
        return self.user_profiles.get(user_id)

    async def get_personalized_context(self, user_id: str) -> Dict[str, Any]:
        """
        Get personalized context for a user
        """
        profile = await self.get_user_profile(user_id)
        if not profile:
            # Create a default profile if it doesn't exist
            await self.create_user_profile(user_id)
            profile = await self.get_user_profile(user_id)

        # Get reading context
        reading_context = await self.reading_context_service.get_user_reading_context(user_id)

        # Get reading insights
        reading_insights = await self.reading_context_service.get_reading_insights(user_id)

        return {
            "user_profile": {
                "reading_level": profile.reading_level,
                "interests": profile.interests,
                "learning_goals": profile.learning_goals,
                "preferred_formats": profile.preferred_formats,
                "accessibility_needs": profile.accessibility_needs,
                "preferences": profile.preferences
            },
            "reading_context": reading_context,
            "reading_insights": reading_insights,
            "personalization_score": self._calculate_personalization_score(reading_context, reading_insights)
        }

    def _calculate_personalization_score(self, reading_context: Dict[str, Any], reading_insights: Dict[str, Any]) -> float:
        """
        Calculate a personalization score based on available user data
        """
        score = 0.0

        # Add points for various factors
        if reading_context.get("pages_visited"):
            score += min(len(reading_context["pages_visited"]) * 0.1, 0.3)  # Max 0.3 for pages visited

        if reading_context.get("total_time_spent", 0) > 0:
            score += min(reading_context["total_time_spent"] / 3600 * 0.2, 0.2)  # Max 0.2 for time spent

        if reading_insights.get("most_visited_page"):
            score += 0.1

        if reading_insights.get("reading_frequency") and reading_insights["reading_frequency"] != "new_user":
            score += 0.1

        return min(score, 1.0)  # Cap at 1.0

    async def personalize_response(self, user_id: str, response: str, query: str) -> str:
        """
        Personalize a response based on user profile and context
        """
        personalization_context = await self.get_personalized_context(user_id)

        # Adjust response based on reading level
        reading_level = personalization_context["user_profile"]["reading_level"]
        adjusted_response = await self._adjust_for_reading_level(response, reading_level)

        # Add relevant connections based on user interests
        interests = personalization_context["user_profile"]["interests"]
        if interests:
            adjusted_response = await self._connect_to_interests(adjusted_response, interests, query)

        # Consider accessibility needs
        accessibility_needs = personalization_context["user_profile"]["accessibility_needs"]
        if accessibility_needs:
            adjusted_response = await self._apply_accessibility_adjustments(adjusted_response, accessibility_needs)

        return adjusted_response

    async def _adjust_for_reading_level(self, response: str, reading_level: str) -> str:
        """
        Adjust response complexity based on user's reading level
        """
        if reading_level == "beginner":
            # Simplify the response
            return f"[Beginner-friendly explanation]: {response}\n\nThis concept explained in simpler terms for easier understanding."
        elif reading_level == "advanced":
            # Add more technical depth
            return f"{response}\n\n[Advanced note]: For deeper understanding, consider the technical implications of this concept."
        else:
            # Intermediate - return as is but possibly enhance
            return response

    async def _connect_to_interests(self, response: str, interests: List[str], query: str) -> str:
        """
        Connect the response to user's interests
        """
        if not interests:
            return response

        # Simple approach: mention how the topic relates to user interests
        interest_str = ", ".join(interests[:3])  # Limit to first 3 interests
        return f"{response}\n\nThis concept may be particularly relevant to your interests in {interest_str}."

    async def _apply_accessibility_adjustments(self, response: str, accessibility_needs: List[str]) -> str:
        """
        Apply accessibility adjustments to the response
        """
        adjusted_response = response

        for need in accessibility_needs:
            if "visual" in need.lower():
                # Add more descriptive text for visual content
                adjusted_response += "\n\n[Visual description]: This concept involves visual elements that can be understood through description."
            elif "text" in need.lower():
                # Ensure text is clear and well-structured
                pass  # Our responses are already text-based

        return adjusted_response

    async def get_personalized_recommendations(self, user_id: str, current_topic: str = None) -> List[Dict[str, str]]:
        """
        Get personalized content recommendations for the user
        """
        personalization_context = await self.get_personalized_context(user_id)
        recommendations = []

        # Based on interests
        interests = personalization_context["user_profile"]["interests"]
        if interests:
            for interest in interests[:2]:  # Limit to 2 interests
                recommendations.append({
                    "type": "interest_based",
                    "title": f"Content related to {interest}",
                    "description": f"Recommended content based on your interest in {interest}",
                    "link": f"/docs/search?q={interest}"
                })

        # Based on reading history
        pages_visited = personalization_context["reading_context"]["pages_visited"]
        if pages_visited and current_topic:
            recommendations.append({
                "type": "sequential",
                "title": "Continue reading",
                "description": f"Continue with content related to {current_topic}",
                "link": f"/docs/{current_topic}"
            })

        # Based on learning goals
        goals = personalization_context["user_profile"]["learning_goals"]
        if goals:
            for goal in goals[:1]:  # Limit to 1 goal
                recommendations.append({
                    "type": "goal_aligned",
                    "title": f"Progress toward {goal}",
                    "description": f"Content to help you achieve your goal of learning about {goal}",
                    "link": f"/docs/search?q={goal}"
                })

        return recommendations