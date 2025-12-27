from typing import Dict, Any, List, Optional
from .openrouter_agent import OpenRouterAgent
from .chatkit_agent import ChatKitAgent
from .claude_agent import ClaudeAgent, ClaudeSubAgent
from api.rag.rag_service import RAGService
import asyncio

class AgentOrchestrator:
    def __init__(self, rag_service: RAGService):
        self.openrouter_agent = OpenRouterAgent()
        self.chatkit_agent = ChatKitAgent()
        self.claude_agent = ClaudeAgent()
        self.claude_sub_agent = ClaudeSubAgent(self.claude_agent)
        self.rag_service = rag_service

    async def process_user_query(
        self,
        user_id: str,
        query: str,
        conversation_id: Optional[str] = None,
        context: Optional[Dict[str, Any]] = None,
        language: str = "en"  # Add language parameter
    ) -> Dict[str, Any]:
        """
        Process a user query through the agent system
        """
        # Create a new conversation if one doesn't exist
        if not conversation_id:
            conversation = await self.chatkit_agent.create_conversation(
                participants=[user_id],
                metadata={"type": "ai_native_book_query", "user_id": user_id}
            )
            conversation_id = conversation.id

        # Add the user's message to the conversation
        user_message = await self.chatkit_agent.send_message(
            conversation_id=conversation_id,
            user_id=user_id,
            text=query
        )

        # Retrieve relevant context from RAG system
        rag_result = await self.rag_service.query(
            query=query,
            user_id=user_id,
            context=context,
            language=language  # Pass the language parameter
        )

        # Prepare the prompt for the LLM with RAG context
        system_prompt = """You are an AI assistant for the AI-Native Book. Your role is to answer questions based on the content of the book.
        Always provide answers that are grounded in the provided context. If the answer is not available in the context, clearly state that the information is not in the book."""

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query},
            {"role": "assistant", "content": f"Based on the following context from the AI-Native Book: {rag_result['context_used']}"}
        ]

        # Get response from OpenRouter
        llm_response = await self.openrouter_agent.chat_completion(
            messages=messages,
            temperature=0.3  # Lower temperature for more factual responses
        )

        # Extract the assistant's reply
        assistant_reply = llm_response["choices"][0]["message"]["content"]

        # Add the assistant's response to the conversation
        assistant_message = await self.chatkit_agent.send_message(
            conversation_id=conversation_id,
            user_id="assistant",
            text=assistant_reply,
            metadata={
                "sources": rag_result["sources"],
                "context_used": rag_result["context_used"],
                "model_used": self.openrouter_agent.model
            }
        )

        # Process with additional context
        processed_response = await self.chatkit_agent.process_message_with_context(
            conversation_id=conversation_id,
            user_id="assistant",
            message=assistant_reply,
            context=rag_result
        )

        return {
            "conversation_id": conversation_id,
            "user_message_id": user_message.id,
            "assistant_message_id": assistant_message.id,
            "answer": assistant_reply,
            "sources": rag_result["sources"],
            "context_used": rag_result["context_used"],
            "processed_response": processed_response,
            "usage": llm_response.get("usage", {})
        }

    async def process_with_claude_reasoning(self, query: str, context: str) -> Dict[str, Any]:
        """
        Process a query using Claude's reasoning capabilities
        """
        reasoning_result = await self.claude_sub_agent.reasoning_agent(query, context)
        return reasoning_result

    async def enrich_content_with_claude(self, content: str) -> Dict[str, Any]:
        """
        Enrich content using Claude's enrichment capabilities
        """
        enrichment_result = await self.claude_sub_agent.enrichment_agent(content)
        return enrichment_result

    async def validate_with_claude(self, content: str, criteria: List[str]) -> Dict[str, Any]:
        """
        Validate content using Claude's validation capabilities
        """
        validation_result = await self.claude_sub_agent.validation_agent(content, criteria)
        return validation_result

    async def get_conversation_history(self, conversation_id: str) -> List[Dict[str, Any]]:
        """
        Get the history of a conversation
        """
        messages = await self.chatkit_agent.get_conversation_messages(conversation_id)
        return [
            {
                "id": msg.id,
                "user_id": msg.user_id,
                "text": msg.text,
                "timestamp": msg.timestamp,
                "metadata": msg.metadata
            }
            for msg in messages
        ]

    async def create_agent_for_task(self, task_type: str, config: Dict[str, Any]) -> Any:
        """
        Create a specialized agent for a specific task
        """
        if task_type == "question_answering":
            return QuestionAnsweringAgent(self)
        elif task_type == "summarization":
            return SummarizationAgent(self)
        elif task_type == "translation":
            return TranslationAgent(self)
        else:
            raise ValueError(f"Unknown task type: {task_type}")

class QuestionAnsweringAgent:
    def __init__(self, orchestrator: AgentOrchestrator):
        self.orchestrator = orchestrator

    async def answer(self, user_id: str, query: str, context: Optional[Dict[str, Any]] = None, language: str = "en") -> Dict[str, Any]:
        """
        Answer a question using the orchestrator
        """
        return await self.orchestrator.process_user_query(
            user_id=user_id,
            query=query,
            context=context,
            language=language  # Pass the language parameter
        )

class SummarizationAgent:
    def __init__(self, orchestrator: AgentOrchestrator):
        self.orchestrator = orchestrator

    async def summarize(self, content: str, max_length: int = 100) -> str:
        """
        Summarize content using the LLM
        """
        messages = [
            {"role": "system", "content": f"You are a helpful assistant that creates concise summaries. Keep the summary under {max_length} words."},
            {"role": "user", "content": f"Please summarize the following content: {content}"}
        ]

        response = await self.orchestrator.openrouter_agent.chat_completion(
            messages=messages,
            max_tokens=max_length * 2  # Rough estimate: 2 tokens per word
        )

        return response["choices"][0]["message"]["content"]

class TranslationAgent:
    def __init__(self, orchestrator: AgentOrchestrator):
        self.orchestrator = orchestrator

    async def translate(self, text: str, target_language: str = "en") -> str:
        """
        Translate text to the target language
        """
        messages = [
            {"role": "system", "content": f"You are a professional translator. Translate the following text to {target_language}."},
            {"role": "user", "content": text}
        ]

        response = await self.orchestrator.openrouter_agent.chat_completion(messages=messages)
        return response["choices"][0]["message"]["content"]