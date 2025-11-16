import os
from dotenv import load_dotenv
from typing import Dict, Any
from google import genai
from openai import AsyncOpenAI

load_dotenv()

class AIService:
    def __init__(self):
        self.gemini_api_key = os.getenv("GEMINI_API_KEY")
        self.perplexity_api_key = os.getenv("PERPLEXITY_API_KEY")
        self.deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")

        self.gemini_client = genai.Client()

        # Initialize Perplexity client (uses OpenAI-compatible API)
        if self.perplexity_api_key:
            self.perplexity_client = AsyncOpenAI(
                api_key=self.perplexity_api_key,
                base_url="https://api.perplexity.ai"
            )
        
        # Initialize DeepSeek client (uses OpenAI-compatible API)
        if self.deepseek_api_key:
            self.deepseek_client = AsyncOpenAI(
                api_key=self.deepseek_api_key,
                base_url="https://api.deepseek.com"
            )

    async def ask_gemini(self, prompt: str, model: str) -> Dict[str, Any]:
        """
        Call Google Gemini API
        Model examples: gemini-pro, gemini-1.5-pro, gemini-1.5-flash
        """
        if not self.gemini_api_key:
            raise ValueError("GEMINI_API_KEY not configured")
        
        try:
            response = self.gemini_client.models.generate_content(
                model=model,
                contents=prompt,
            )
            return {
                "model": model,
                "response": response.text,
                "usage": {
                    "prompt_tokens": response.usage_metadata.prompt_token_count if hasattr(response, 'usage_metadata') else None,
                    "completion_tokens": response.usage_metadata.candidates_token_count if hasattr(response, 'usage_metadata') else None,
                }
            }
        except Exception as e:
            raise ValueError(f"Gemini API error: {str(e)}")

    async def ask_perplexity(self, prompt: str, model: str) -> Dict[str, Any]:
        """
        Call Perplexity API
        Model examples: llama-3.1-sonar-small-128k-online, llama-3.1-sonar-large-128k-online
        """
        if not self.perplexity_api_key:
            raise ValueError("PERPLEXITY_API_KEY not configured")
        
        try:
            response = await self.perplexity_client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return {
                "model": model,
                "response": response.choices[0].message.content,
                "usage": {
                    "prompt_tokens": response.usage.prompt_tokens,
                    "completion_tokens": response.usage.completion_tokens,
                    "total_tokens": response.usage.total_tokens
                }
            }
        except Exception as e:
            raise ValueError(f"Perplexity API error: {str(e)}")

    async def ask_deepseek(self, prompt: str, model: str) -> Dict[str, Any]:
        """
        Call DeepSeek API
        Model examples: deepseek-chat, deepseek-coder
        """
        if not self.deepseek_api_key:
            raise ValueError("DEEPSEEK_API_KEY not configured")
        
        try:
            response = await self.deepseek_client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return {
                "model": model,
                "response": response.choices[0].message.content,
                "usage": {
                    "prompt_tokens": response.usage.prompt_tokens,
                    "completion_tokens": response.usage.completion_tokens,
                    "total_tokens": response.usage.total_tokens
                }
            }
        except Exception as e:
            raise ValueError(f"DeepSeek API error: {str(e)}")

    async def ask_ai(self, ai_model_name: str, prompt: str, model: str) -> Dict[str, Any]:
        if ai_model_name == "gemini":
            return await self.ask_gemini(prompt, model)
        elif ai_model_name == "perplexity":
            return await self.ask_perplexity(prompt, model)
        elif ai_model_name == "deepseek":
            return await self.ask_deepseek(prompt, model)
        else:
            raise ValueError("Invalid AI model name")
