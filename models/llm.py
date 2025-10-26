"""
LLM Integration with Ollama (Llama3.1 and Mistral)
"""
import ollama
from typing import Dict, List, Optional, Any, AsyncGenerator
import json
from datetime import datetime


class OllamaLLM:
    """Wrapper for Ollama LLM integration"""
    
    def __init__(self, model: str = "llama3.1", host: str = "http://localhost:11434"):
        """
        Initialize Ollama LLM
        
        Args:
            model: Model name (llama3.1 or mistral)
            host: Ollama server host
        """
        self.model = model
        self.host = host
        self.client = ollama.Client(host=host)
        
    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        stream: bool = False
    ) -> str:
        """
        Generate text from prompt
        
        Args:
            prompt: User prompt
            system_prompt: System prompt for context
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            stream: Whether to stream response
            
        Returns:
            Generated text
        """
        messages = []
        
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        
        messages.append({"role": "user", "content": prompt})
        
        options = {
            "temperature": temperature,
        }
        
        if max_tokens:
            options["num_predict"] = max_tokens
        
        try:
            response = self.client.chat(
                model=self.model,
                messages=messages,
                stream=stream,
                options=options
            )
            
            if stream:
                return response
            else:
                return response['message']['content']
                
        except Exception as e:
            print(f"Error generating text: {e}")
            raise
    
    async def generate_async(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ) -> str:
        """
        Async generate text from prompt
        
        Args:
            prompt: User prompt
            system_prompt: System prompt for context
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            
        Returns:
            Generated text
        """
        # Note: ollama library doesn't have native async support yet
        # This is a synchronous call wrapped for async context
        return self.generate(prompt, system_prompt, temperature, max_tokens, stream=False)
    
    def generate_stream(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7
    ) -> AsyncGenerator[str, None]:
        """
        Generate text with streaming
        
        Args:
            prompt: User prompt
            system_prompt: System prompt for context
            temperature: Sampling temperature
            
        Yields:
            Generated text chunks
        """
        messages = []
        
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        
        messages.append({"role": "user", "content": prompt})
        
        try:
            stream = self.client.chat(
                model=self.model,
                messages=messages,
                stream=True,
                options={"temperature": temperature}
            )
            
            for chunk in stream:
                if 'message' in chunk and 'content' in chunk['message']:
                    yield chunk['message']['content']
                    
        except Exception as e:
            print(f"Error in streaming generation: {e}")
            raise
    
    def chat(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        stream: bool = False
    ) -> str:
        """
        Chat with conversation history
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            temperature: Sampling temperature
            stream: Whether to stream response
            
        Returns:
            Generated response
        """
        try:
            response = self.client.chat(
                model=self.model,
                messages=messages,
                stream=stream,
                options={"temperature": temperature}
            )
            
            if stream:
                return response
            else:
                return response['message']['content']
                
        except Exception as e:
            print(f"Error in chat: {e}")
            raise
    
    def is_available(self) -> bool:
        """
        Check if Ollama is available
        
        Returns:
            True if Ollama is running and model is available
        """
        try:
            models = self.client.list()
            # Handle both dict and list return types
            if isinstance(models, dict):
                model_list = models.get('models', [])
            else:
                model_list = models
            
            # Get model names
            model_names = []
            for m in model_list:
                if isinstance(m, dict):
                    model_names.append(m.get('name', ''))
                else:
                    model_names.append(str(m))
            
            return any(self.model in name for name in model_names)
        except Exception as e:
            print(f"Error checking Ollama availability: {e}")
            return False
    
    def pull_model(self) -> bool:
        """
        Pull the model if not available
        
        Returns:
            True if successful
        """
        try:
            self.client.pull(self.model)
            return True
        except Exception as e:
            print(f"Error pulling model: {e}")
            return False


class LLMManager:
    """Manager for multiple LLM models"""
    
    def __init__(self):
        """Initialize LLM Manager"""
        self.models = {
            "llama3.1": OllamaLLM(model="llama3.1"),
            "mistral": OllamaLLM(model="mistral")
        }
        self.default_model = "llama3.1"
    
    def get_model(self, model_name: Optional[str] = None) -> OllamaLLM:
        """
        Get LLM model by name
        
        Args:
            model_name: Name of model (llama3.1 or mistral)
            
        Returns:
            OllamaLLM instance
        """
        if model_name is None:
            model_name = self.default_model
        
        if model_name not in self.models:
            raise ValueError(f"Model {model_name} not available. Available models: {list(self.models.keys())}")
        
        return self.models[model_name]
    
    def generate(
        self,
        prompt: str,
        model_name: Optional[str] = None,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        stream: bool = False
    ) -> str:
        """
        Generate text using specified model
        
        Args:
            prompt: User prompt
            model_name: Model to use
            system_prompt: System prompt
            temperature: Sampling temperature
            stream: Whether to stream response
            
        Returns:
            Generated text
        """
        model = self.get_model(model_name)
        return model.generate(prompt, system_prompt, temperature, stream=stream)
    
    def check_health(self) -> Dict[str, Any]:
        """
        Check health of all models
        
        Returns:
            Dict with model availability status
        """
        health = {}
        for name, model in self.models.items():
            health[name] = {
                "available": model.is_available(),
                "host": model.host
            }
        return health


# Global LLM Manager instance
llm_manager = LLMManager()
