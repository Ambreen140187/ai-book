from typing import Dict, Any, List, Optional
from pydantic import BaseModel
import asyncio
import time
from datetime import datetime
import uuid

class ReadingSession(BaseModel):
    session_id: str
    user_id: str
    start_time: float
    end_time: Optional[float] = None
    current_page: Optional[str] = None
    current_section: Optional[str] = None
    progress: float = 0.0
    pages_visited: List[str] = []
    time_spent: Dict[str, float] = {}  # Time spent on each page
    last_activity: float
    metadata: Optional[Dict[str, Any]] = None

class ReadingContextService:
    def __init__(self):
        # In a real implementation, this would connect to a database
        # For now, we'll use in-memory storage
        self.sessions: Dict[str, ReadingSession] = {}
        self.user_sessions: Dict[str, List[str]] = {}  # user_id -> [session_ids]

    async def create_reading_session(self, user_id: str, initial_page: str = None, metadata: Optional[Dict[str, Any]] = None) -> ReadingSession:
        """
        Create a new reading session for a user
        """
        session_id = str(uuid.uuid4())
        session = ReadingSession(
            session_id=session_id,
            user_id=user_id,
            start_time=time.time(),
            current_page=initial_page,
            last_activity=time.time(),
            metadata=metadata or {}
        )

        self.sessions[session_id] = session

        if user_id not in self.user_sessions:
            self.user_sessions[user_id] = []
        self.user_sessions[user_id].append(session_id)

        return session

    async def update_reading_position(self, session_id: str, page: str, section: str = None, progress: float = 0.0) -> bool:
        """
        Update the user's reading position
        """
        if session_id not in self.sessions:
            return False

        session = self.sessions[session_id]
        session.current_page = page
        session.current_section = section
        session.progress = progress
        session.last_activity = time.time()

        # Track pages visited
        if page not in session.pages_visited:
            session.pages_visited.append(page)

        # Update time tracking
        if page not in session.time_spent:
            session.time_spent[page] = 0.0

        return True

    async def record_page_time(self, session_id: str, page: str, time_spent: float) -> bool:
        """
        Record time spent on a specific page
        """
        if session_id not in self.sessions:
            return False

        session = self.sessions[session_id]
        if page not in session.time_spent:
            session.time_spent[page] = 0.0
        session.time_spent[page] += time_spent
        session.last_activity = time.time()

        return True

    async def get_user_reading_context(self, user_id: str) -> Dict[str, Any]:
        """
        Get the current reading context for a user
        """
        # Get the most recent active session
        if user_id not in self.user_sessions or not self.user_sessions[user_id]:
            return {
                "current_page": None,
                "current_section": None,
                "progress": 0.0,
                "total_time_spent": 0.0,
                "pages_visited": [],
                "reading_sessions": 0,
                "last_active": None
            }

        # Find the most recent session that's still active (no end_time)
        active_sessions = [
            self.sessions[sid] for sid in self.user_sessions[user_id]
            if sid in self.sessions and self.sessions[sid].end_time is None
        ]

        if active_sessions:
            current_session = active_sessions[-1]  # Most recent
        else:
            # Get the most recent session regardless of status
            session_ids = self.user_sessions[user_id]
            current_session = self.sessions[session_ids[-1]]

        total_time_spent = sum(current_session.time_spent.values())

        return {
            "current_page": current_session.current_page,
            "current_section": current_session.current_section,
            "progress": current_session.progress,
            "total_time_spent": total_time_spent,
            "pages_visited": current_session.pages_visited,
            "reading_sessions": len(self.user_sessions[user_id]),
            "last_active": datetime.fromtimestamp(current_session.last_activity).isoformat() if current_session.last_activity else None,
            "session_id": current_session.session_id
        }

    async def get_reading_history(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get reading history for a user
        """
        if user_id not in self.user_sessions:
            return []

        session_ids = self.user_sessions[user_id][-limit:]  # Get last 'limit' sessions
        history = []

        for sid in session_ids:
            if sid in self.sessions:
                session = self.sessions[sid]
                history.append({
                    "session_id": session.session_id,
                    "start_time": datetime.fromtimestamp(session.start_time).isoformat() if session.start_time else None,
                    "end_time": datetime.fromtimestamp(session.end_time).isoformat() if session.end_time else None,
                    "current_page": session.current_page,
                    "pages_visited": session.pages_visited,
                    "total_time_spent": sum(session.time_spent.values()),
                    "progress": session.progress,
                    "metadata": session.metadata
                })

        return history

    async def end_reading_session(self, session_id: str) -> bool:
        """
        End a reading session
        """
        if session_id not in self.sessions:
            return False

        session = self.sessions[session_id]
        session.end_time = time.time()
        session.last_activity = time.time()

        return True

    async def get_reading_insights(self, user_id: str) -> Dict[str, Any]:
        """
        Get reading insights and analytics for a user
        """
        context = await self.get_user_reading_context(user_id)
        history = await self.get_reading_history(user_id, limit=5)

        # Calculate insights
        total_pages_visited = len(set(page for session in history for page in session.get("pages_visited", [])))
        avg_time_per_page = 0
        if context["pages_visited"]:
            avg_time_per_page = context["total_time_spent"] / len(context["pages_visited"])

        most_visited_page = None
        if context["pages_visited"]:
            from collections import Counter
            page_counts = Counter(context["pages_visited"])
            most_visited_page = page_counts.most_common(1)[0][0]

        return {
            "total_pages_visited": total_pages_visited,
            "average_time_per_page": avg_time_per_page,
            "most_visited_page": most_visited_page,
            "reading_frequency": self._calculate_reading_frequency(history),
            "reading_speed": self._calculate_reading_speed(history),
            "preferred_times": self._get_preferred_reading_times(history)
        }

    def _calculate_reading_frequency(self, history: List[Dict[str, Any]]) -> str:
        """
        Calculate reading frequency (e.g., daily, weekly)
        """
        if len(history) < 2:
            return "new_user"

        # Calculate average days between sessions
        session_dates = [datetime.fromisoformat(session["start_time"]) for session in history if session["start_time"]]
        if len(session_dates) < 2:
            return "new_user"

        session_dates.sort()
        total_days = (session_dates[-1] - session_dates[0]).days
        avg_frequency = total_days / len(session_dates) if len(session_dates) > 1 else 0

        if avg_frequency <= 1.5:
            return "daily"
        elif avg_frequency <= 3:
            return "frequent"
        elif avg_frequency <= 7:
            return "weekly"
        else:
            return "occasional"

    def _calculate_reading_speed(self, history: List[Dict[str, Any]]) -> str:
        """
        Calculate reading speed based on time spent vs content consumed
        """
        # This is a simplified calculation
        # In a real implementation, you'd have content length data
        total_time = sum(session["total_time_spent"] for session in history)
        total_pages = sum(len(session["pages_visited"]) for session in history)

        if total_pages == 0:
            return "unknown"

        avg_time_per_page = total_time / total_pages

        if avg_time_per_page < 60:  # Less than 1 minute per page
            return "fast"
        elif avg_time_per_page < 180:  # Less than 3 minutes per page
            return "moderate"
        else:
            return "slow"

    def _get_preferred_reading_times(self, history: List[Dict[str, Any]]) -> List[str]:
        """
        Get preferred reading times of day
        """
        hours = []
        for session in history:
            if session["start_time"]:
                dt = datetime.fromisoformat(session["start_time"])
                hours.append(dt.hour)

        if not hours:
            return ["unknown"]

        # Group hours into time ranges
        time_ranges = []
        for hour in hours:
            if 5 <= hour < 12:
                time_ranges.append("morning")
            elif 12 <= hour < 17:
                time_ranges.append("afternoon")
            elif 17 <= hour < 21:
                time_ranges.append("evening")
            else:
                time_ranges.append("night")

        from collections import Counter
        time_counts = Counter(time_ranges)
        return [time_range for time_range, count in time_counts.most_common(2)]