from typing import List, Dict, Any, Optional, Tuple
from .qdrant_client import QdrantClient
from .grounding_validator import GroundingValidator
from pydantic import BaseModel
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

class Document(BaseModel):
    id: str
    content: str
    metadata: Dict[str, Any]

class RAGService:
    def __init__(self, qdrant_client: QdrantClient):
        self.qdrant_client = qdrant_client
        self.model_name = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")  # Default model
        self.grounding_validator = GroundingValidator(self)

    async def query(
        self,
        query: str,
        user_id: Optional[str] = None,
        context: Optional[Dict[str, Any]] = None,
        enforce_grounding: bool = True,
        language: str = "en"  # Add language parameter
    ) -> Dict[str, Any]:
        """
        Query the RAG system to get a contextual answer
        """
        # Search for relevant documents
        search_results = await self.qdrant_client.similarity_search(
            query=query,
            k=4  # Get top 4 most similar documents
        )

        # Extract content from search results
        context_texts = [result["content"] for result in search_results]
        sources = [
            {
                "id": result["id"],
                "content": result["content"][:200] + "...",  # Truncate for display
                "metadata": result["metadata"],
                "score": result["score"]
            }
            for result in search_results
        ]

        # Generate answer using the context
        answer = await self._generate_answer(query, context_texts, language)

        # Validate grounding if requested
        if enforce_grounding:
            grounding_result = await self.grounding_validator.validate_response_grounding(
                query=query,
                response=answer,
                sources=sources
            )

            if not grounding_result["validation_passed"]:
                # If grounding fails, generate a safer response
                answer = await self.grounding_validator.enforce_book_only_grounding(
                    query=query,
                    response=answer,
                    sources=sources
                )

        return {
            "answer": answer,
            "sources": sources,
            "context_used": context_texts,
            "query": query,
            "language": language,
            "grounding_validation": grounding_result if enforce_grounding else None
        }

    async def embed_documents(self, documents: List[Document]) -> List[str]:
        """
        Embed and store documents in the vector database
        """
        texts = [doc.content for doc in documents]
        metadatas = [doc.metadata for doc in documents]
        ids = [doc.id for doc in documents]

        # Add texts to vector store
        inserted_ids = await self.qdrant_client.add_texts(
            texts=texts,
            metadatas=metadatas,
            ids=ids
        )

        return inserted_ids

    async def _generate_answer(self, query: str, context_texts: List[str], language: str = "en") -> str:
        """
        Generate an answer using the context and query
        In a real implementation, this would call an LLM API
        """
        # Create context string
        context_str = "\n\n".join(context_texts)

        # Mock answer generation - in real implementation would use actual LLM
        if language == "ur":
            # Urdu responses
            mock_answers = [
                f"فراہم کردہ سیاق و سباق کی بنیاد پر، '{query}' کا جواب ان دستاویزات میں ذکر کردہ تصورات سے متعلق ہے۔",
                f"'{query}' کے بارے میں معلومات درج ذیل ذرائع میں پائی جا سکتی ہے، جو متعلقہ موضوعات پر تبصروں کا ذکر کرتے ہیں۔",
                f"فراہم کردہ سیاق کے مطابق، '{query}' ان دستاویزات میں بیان کردہ اصولوں اور اعمال سے منسلک ہے۔",
                f"معلوم شدہ دستاویزات '{query}' کے بارے میں بصیرت فراہم کرتے ہیں، اہم پہلوؤں اور امور کو اجاگر کرتے ہیں۔"
            ]
        else:
            # English responses
            mock_answers = [
                f"Based on the provided context, the answer to '{query}' is related to the concepts mentioned in the retrieved documents.",
                f"The information about '{query}' can be found in the following sources, which discuss relevant topics.",
                f"According to the context provided, '{query}' is connected to the principles and practices outlined in the documents.",
                f"The retrieved documents provide insights into '{query}', highlighting important aspects and considerations."
            ]

        import random
        return random.choice(mock_answers) + f"\n\nContext length: {len(context_texts)} documents used."

    async def _call_llm(self, prompt: str) -> str:
        """
        Call the language model with the given prompt
        In a real implementation, this would call OpenAI, Anthropic, or similar
        """
        # This is a placeholder for actual LLM call
        # Would use openai, anthropic, or other LLM API
        pass

    async def delete_document(self, doc_id: str) -> bool:
        """
        Delete a document by ID
        """
        return await self.qdrant_client.delete_texts([doc_id])

    async def update_document(self, doc: Document) -> bool:
        """
        Update a document by deleting the old one and adding the new one
        """
        # Delete old document
        await self.qdrant_client.delete_texts([doc.id])

        # Add updated document
        inserted_ids = await self.qdrant_client.add_texts(
            texts=[doc.content],
            metadatas=[doc.metadata],
            ids=[doc.id]
        )

        return len(inserted_ids) > 0