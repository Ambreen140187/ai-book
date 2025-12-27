from typing import Dict, Any, List
import re
from .qdrant_client import QdrantClient
from .rag_service import RAGService

class GroundingValidator:
    def __init__(self, rag_service: RAGService):
        self.rag_service = rag_service
        self.qdrant_client = rag_service.qdrant_client

    async def validate_response_grounding(
        self,
        query: str,
        response: str,
        sources: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Validate that the response is properly grounded in the provided sources
        """
        # Check if the response content is supported by the sources
        grounding_score = await self._calculate_grounding_score(response, sources)

        # Identify any claims in the response not supported by sources
        unsupported_claims = await self._find_unsupported_claims(response, sources)

        # Check for hallucinations
        hallucinations = await self._detect_hallucinations(query, response, sources)

        is_valid = grounding_score > 0.7 and len(unsupported_claims) == 0 and len(hallucinations) == 0

        return {
            "is_valid": is_valid,
            "grounding_score": grounding_score,
            "unsupported_claims": unsupported_claims,
            "hallucinations": hallucinations,
            "validation_passed": is_valid,
            "message": "Response is properly grounded in book content" if is_valid else "Response contains information not supported by the book"
        }

    async def _calculate_grounding_score(self, response: str, sources: List[Dict[str, Any]]) -> float:
        """
        Calculate a grounding score based on how much of the response is supported by sources
        """
        if not sources:
            return 0.0

        response_lower = response.lower()
        supported_content = 0
        total_content = len(response.split())

        for source in sources:
            source_content = source.get("content", "").lower()
            # Count overlapping words/phrases
            source_words = set(source_content.split())
            response_words = set(response_lower.split())
            overlap = len(source_words.intersection(response_words))
            supported_content += overlap

        # Normalize the score
        if total_content == 0:
            return 1.0 if not sources else 0.0

        score = min(1.0, supported_content / total_content)
        return score

    async def _find_unsupported_claims(self, response: str, sources: List[Dict[str, Any]]) -> List[str]:
        """
        Identify claims in the response that are not supported by the sources
        """
        claims = self._extract_claims(response)
        unsupported_claims = []

        for claim in claims:
            is_supported = await self._is_claim_supported(claim, sources)
            if not is_supported:
                unsupported_claims.append(claim)

        return unsupported_claims

    def _extract_claims(self, text: str) -> List[str]:
        """
        Extract potential claims/statements from the text
        """
        # Simple approach: split by sentences and identify statements
        sentences = re.split(r'[.!?]+', text)
        claims = []

        for sentence in sentences:
            sentence = sentence.strip()
            if sentence and not sentence.isspace():
                # Filter out questions and obvious non-claims
                if not sentence.strip().endswith('?') and len(sentence.split()) > 3:
                    claims.append(sentence)

        return claims

    async def _is_claim_supported(self, claim: str, sources: List[Dict[str, Any]]) -> bool:
        """
        Check if a claim is supported by any of the sources
        """
        claim_lower = claim.lower()

        for source in sources:
            source_content = source.get("content", "").lower()

            # Check for semantic similarity or keyword overlap
            if self._text_contains_claim(source_content, claim_lower):
                return True

        return False

    def _text_contains_claim(self, text: str, claim: str) -> bool:
        """
        Check if text contains or is related to the claim
        """
        # Simple keyword matching with some flexibility
        claim_words = set(claim.split())
        text_words = set(text.split())

        # If more than 50% of claim words appear in text, consider it supported
        if len(claim_words) == 0:
            return True

        overlap = len(claim_words.intersection(text_words))
        return overlap / len(claim_words) > 0.3

    async def _detect_hallucinations(self, query: str, response: str, sources: List[Dict[str, Any]]) -> List[str]:
        """
        Detect potential hallucinations in the response
        """
        hallucinations = []

        # Look for specific patterns that might indicate hallucinations
        response_lower = response.lower()

        # Check for common hallucination indicators
        hallucination_indicators = [
            r'\b(according to|as mentioned in|stated in)\s+(the\s+)?[^,.\n]*\s+book\b',
            r'\b(chapter|section|page)\s+\d+\b',
            r'\b(see also|refer to)\s+[^,.\n]*\s+(chapter|section)\b',
        ]

        for indicator in hallucination_indicators:
            matches = re.findall(indicator, response_lower)
            if matches:
                hallucinations.extend(matches)

        # Check if the response makes claims about specific details not in sources
        for source in sources:
            source_content = source.get("content", "")
            # Look for specific named entities, dates, or statistics that might be hallucinated
            pass  # Implementation would require more sophisticated NLP

        return hallucinations

    async def enforce_book_only_grounding(self, query: str, response: str, sources: List[Dict[str, Any]]) -> str:
        """
        Ensure the response only contains information from the book
        """
        validation_result = await self.validate_response_grounding(query, response, sources)

        if validation_result["is_valid"]:
            return response
        else:
            # Generate a safer response based only on supported content
            return await self._generate_safe_response(query, sources, validation_result)

    async def _generate_safe_response(self, query: str, sources: List[Dict[str, Any]], validation_result: Dict[str, Any]) -> str:
        """
        Generate a response that is guaranteed to be grounded in the sources
        """
        # This would typically call an LLM with instructions to only use provided sources
        # For now, we'll create a template response

        if not sources:
            return "I couldn't find relevant information in the book to answer your question."

        # Extract the most relevant information from sources
        relevant_info = []
        for source in sources[:2]:  # Use top 2 sources
            content = source.get("content", "")
            # Extract content most relevant to the query
            relevant_info.append(content[:500] + "..." if len(content) > 500 else content)

        safe_response = f"Based on the book content: {' '.join(relevant_info)}\n\nI can only provide information that is directly from the book."

        return safe_response