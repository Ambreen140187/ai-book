from typing import Dict, Any, List, Optional, Tuple
from .rag_service import RAGService
from .qdrant_client import QdrantClient
import re

class ContextAwareService:
    def __init__(self, rag_service: RAGService):
        self.rag_service = rag_service
        self.qdrant_client = rag_service.qdrant_client

    async def process_selected_text_query(
        self,
        query: str,
        selected_text: str,
        user_id: Optional[str] = None,
        additional_context: Optional[Dict[str, Any]] = None,
        language: str = "en"  # Add language parameter
    ) -> Dict[str, Any]:
        """
        Process a query that includes selected text as additional context
        """
        # First, get the standard RAG response
        rag_result = await self.rag_service.query(
            query=query,
            user_id=user_id,
            context=additional_context,
            language=language  # Pass the language parameter
        )

        # Enhance with the selected text context
        enhanced_context = await self._enhance_with_selected_context(
            query=query,
            selected_text=selected_text,
            rag_context=rag_result["context_used"]
        )

        # Generate a response that specifically addresses the selected text
        enhanced_answer = await self._generate_context_aware_response(
            query=query,
            selected_text=selected_text,
            rag_context=rag_result["context_used"],
            rag_answer=rag_result["answer"]
        )

        return {
            "answer": enhanced_answer,
            "sources": rag_result["sources"],
            "context_used": enhanced_context,
            "selected_text": selected_text,
            "original_query": query,
            "enhanced": True
        }

    async def _enhance_with_selected_context(
        self,
        query: str,
        selected_text: str,
        rag_context: List[str]
    ) -> List[str]:
        """
        Enhance the RAG context with the selected text
        """
        # Create a more focused context that includes the selected text
        enhanced_context = []

        # Add the selected text as high-priority context
        enhanced_context.append(f"USER SELECTED TEXT: {selected_text}")

        # Add the original RAG context
        enhanced_context.extend(rag_context)

        # If the selected text is related to specific topics in the RAG context,
        # we might want to emphasize those sections
        related_sections = await self._find_related_sections(selected_text, rag_context)
        enhanced_context.extend(related_sections)

        return enhanced_context

    async def _find_related_sections(self, selected_text: str, rag_context: List[str]) -> List[str]:
        """
        Find sections in the RAG context that are related to the selected text
        """
        related_sections = []
        selected_lower = selected_text.lower()

        for context_section in rag_context:
            if self._calculate_similarity(selected_lower, context_section.lower()) > 0.3:
                related_sections.append(context_section)

        return related_sections

    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """
        Calculate a simple similarity score between two texts
        """
        # Simple word overlap similarity
        words1 = set(text1.split())
        words2 = set(text2.split())

        if not words1 and not words2:
            return 1.0
        if not words1 or not words2:
            return 0.0

        intersection = words1.intersection(words2)
        union = words1.union(words2)

        return len(intersection) / len(union)

    async def _generate_context_aware_response(
        self,
        query: str,
        selected_text: str,
        rag_context: List[str],
        rag_answer: str
    ) -> str:
        """
        Generate a response that specifically addresses the selected text
        """
        # This would typically call an LLM to generate a context-aware response
        # For now, we'll create a mock response that combines the elements
        response_parts = [
            f"Regarding your query '{query}' in the context of the selected text:",
            f"Selected text: '{selected_text}'",
            f"Relevant information: {rag_answer}",
        ]

        # If we had an LLM, we would generate a more sophisticated response
        # that directly connects the query, selected text, and retrieved information
        mock_response = " ".join(response_parts) + f"\n\nBased on the selected text and related content from the book, this is the context-aware response."

        return mock_response

    async def extract_key_concepts_from_selection(self, selected_text: str) -> List[str]:
        """
        Extract key concepts from selected text to improve search
        """
        # Simple approach: extract capitalized words, words following 'the', 'a', 'an', etc.
        # In a real implementation, this would use NLP techniques or an LLM
        words = re.findall(r'\b[A-Z][a-z]+\b|\b[a-z]{4,}\b', selected_text)
        unique_words = list(set(words))

        # Filter for potentially important terms
        key_terms = [word for word in unique_words if len(word) > 3]

        return key_terms[:10]  # Return top 10 terms

    async def search_with_selection_context(
        self,
        query: str,
        selected_text: str
    ) -> Dict[str, Any]:
        """
        Perform a search that takes the selected text into account
        """
        # Extract key concepts from the selected text
        key_concepts = await self.extract_key_concepts_from_selection(selected_text)

        # Create an enhanced query that includes the selected text context
        enhanced_query = f"{query} related to: {selected_text}"
        if key_concepts:
            enhanced_query += f" keywords: {', '.join(key_concepts[:5])}"

        # Perform the search with the enhanced query
        search_results = await self.qdrant_client.similarity_search(
            query=enhanced_query,
            k=6  # Get more results since we have more context
        )

        return {
            "query": query,
            "selected_text": selected_text,
            "key_concepts": key_concepts,
            "enhanced_query": enhanced_query,
            "search_results": search_results
        }