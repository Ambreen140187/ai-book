import anthropic
import os
from typing import Dict, Any, List, Optional
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class ClaudeAgent:
    def __init__(self):
        # Initialize Anthropic client for Claude
        self.client = anthropic.Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )
        self.model = os.getenv("CLAUDE_MODEL", "claude-3-haiku-20240307")  # Default to Haiku for cost efficiency

    async def generate_response(
        self,
        messages: List[Dict[str, str]],
        max_tokens: int = 1024,
        temperature: float = 0.7
    ) -> Dict[str, Any]:
        """
        Generate a response using Claude
        """
        try:
            # Format messages for Claude (it expects a different format than OpenAI)
            formatted_messages = []
            for msg in messages:
                if msg["role"] == "system":
                    # Anthropic uses system messages differently
                    continue
                else:
                    formatted_messages.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })

            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                temperature=temperature,
                system=messages[0]["content"] if messages and messages[0]["role"] == "system" else "You are a helpful AI assistant.",
                messages=formatted_messages
            )

            return {
                "id": response.id,
                "content": response.content[0].text if response.content else "",
                "model": response.model,
                "stop_reason": response.stop_reason,
                "stop_sequence": response.stop_sequence,
                "usage": {
                    "input_tokens": response.usage.input_tokens,
                    "output_tokens": response.usage.output_tokens,
                    "total_tokens": response.usage.input_tokens + response.usage.output_tokens
                }
            }
        except Exception as e:
            raise Exception(f"Error calling Claude API: {str(e)}")

    async def extract_information(self, text: str, extraction_schema: Dict[str, Any]) -> Dict[str, Any]:
        """
        Use Claude to extract structured information from text
        """
        system_prompt = f"""You are an expert information extractor. Extract information according to the following schema: {extraction_schema}"""

        user_prompt = f"Extract the following information from the text:\n\n{text}"

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = await self.generate_response(messages)
        return {"extracted_data": response["content"], "usage": response["usage"]}

    async def summarize_text(self, text: str, max_length: int = 100) -> str:
        """
        Summarize text using Claude
        """
        messages = [
            {"role": "system", "content": f"You are an expert summarizer. Create a concise summary under {max_length} words."},
            {"role": "user", "content": f"Summarize the following text:\n\n{text}"}
        ]

        response = await self.generate_response(messages)
        return response["content"]

    async def classify_content(self, text: str, categories: List[str]) -> str:
        """
        Classify content into one of the given categories
        """
        system_prompt = f"You are a content classifier. Classify the following text into one of these categories: {', '.join(categories)}"

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ]

        response = await self.generate_response(messages)
        return response["content"]

class ClaudeSubAgent:
    """
    A specialized sub-agent using Claude for specific tasks
    """
    def __init__(self, agent: ClaudeAgent):
        self.agent = agent

    async def reasoning_agent(self, query: str, context: str) -> Dict[str, Any]:
        """
        Perform reasoning based on query and context
        """
        system_prompt = """You are a reasoning agent. Analyze the given query and context, then provide a logical response.
        Break down your reasoning into steps and provide a clear conclusion."""

        user_prompt = f"""Query: {query}\n\nContext: {context}\n\nPlease provide your reasoning and conclusion."""

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = await self.agent.generate_response(messages)

        return {
            "reasoning_steps": response["content"],
            "model": response["model"],
            "usage": response["usage"]
        }

    async def enrichment_agent(self, content: str) -> Dict[str, Any]:
        """
        Enrich content with additional information
        """
        system_prompt = """You are an enrichment agent. Enhance the given content by adding relevant details,
        explanations, or examples while maintaining accuracy."""

        user_prompt = f"Please enrich the following content:\n\n{content}"

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = await self.agent.generate_response(messages)

        return {
            "enriched_content": response["content"],
            "model": response["model"],
            "usage": response["usage"]
        }

    async def validation_agent(self, content: str, criteria: List[str]) -> Dict[str, Any]:
        """
        Validate content against specified criteria
        """
        system_prompt = f"""You are a validation agent. Evaluate the given content against the following criteria: {', '.join(criteria)}.
        Provide a detailed assessment."""

        user_prompt = f"Please validate the following content:\n\n{content}"

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = await self.agent.generate_response(messages)

        return {
            "validation_result": response["content"],
            "model": response["model"],
            "usage": response["usage"]
        }