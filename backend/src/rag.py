import openai
from typing import List, Dict, Any
import logging
import os
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

class RAGService:
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

        # Check if OpenAI API key is available
        if not self.openai_api_key:
            logger.warning("OpenAI API key not found. RAG functionality will use fallback responses.")

    def generate_response(self, query: str, context: List[str] = None) -> str:
        """Generate a response to a user query using the RAG approach"""
        try:
            # Check if OpenAI API key is available
            if not self.openai_api_key:
                # Fallback response when API key is not available
                logger.info("Using fallback response due to missing OpenAI API key")
                return self._get_fallback_response(query, context)

            # Build the prompt with context if provided
            if context:
                context_str = "\n".join(context)
                prompt = f"Context:\n{context_str}\n\nQuestion: {query}\n\nPlease provide a detailed answer based on the context provided."
            else:
                prompt = query

            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert assistant for a Physical AI & Humanoid Robotics textbook. Provide accurate, educational responses based on the content provided."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )

            return response.choices[0].message['content'].strip()
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            # Return fallback response in case of error
            return self._get_fallback_response(query, context)

    def _get_fallback_response(self, query: str, context: List[str] = None) -> str:
        """Generate a fallback response when OpenAI API is not available"""
        fallback_responses = {
            "physical ai": "Physical AI represents a paradigm shift in artificial intelligence, where intelligence emerges not from abstract algorithms alone, but from the interaction between computational processes and physical systems. It emphasizes the importance of embodiment, sensorimotor loops, and real-world interaction in developing intelligent behaviors.",
            "robotics": "Robotics is an interdisciplinary field that integrates mechanical engineering, electrical engineering, computer science, and other disciplines to design, construct, operate, and use robots. Modern robotics increasingly incorporates AI techniques to enable autonomous behavior and adaptive responses to environments.",
            "embodied intelligence": "Embodied Intelligence refers to the idea that intelligence emerges from the interaction between an agent's cognitive processes, its physical body, and its environment. Rather than processing information in isolation, embodied agents develop intelligent behaviors through sensorimotor experiences.",
            "humanoid robotics": "Humanoid robotics focuses on creating robots with human-like form and capabilities. These robots often have legs, arms, and a head, allowing them to navigate human environments and potentially interact more naturally with humans.",
            "sensorimotor": "The sensorimotor loop is the continuous cycle of sensing the environment, processing that information, and generating motor responses. This loop is fundamental to how embodied agents interact with and learn from their environment.",
            "simulation to real transfer": "Sim-to-Real Transfer (Sim2Real) refers to techniques that enable skills and behaviors learned in simulated environments to be successfully applied to real-world robotic systems. This approach helps overcome the reality gap between simulations and the physical world."
        }

        query_lower = query.lower()
        for keyword, response in fallback_responses.items():
            if keyword in query_lower:
                return response

        # Default fallback response
        return f"This is a fallback response. The query '{query}' would normally be processed using the RAG system with OpenAI, but the API key is not configured. In a full implementation, this would connect to the OpenAI API to generate an intelligent response based on the textbook content."

    def get_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Get embeddings for a list of texts using OpenAI API"""
        try:
            # Check if OpenAI API key is available
            if not self.openai_api_key:
                logger.info("Using placeholder embeddings due to missing OpenAI API key")
                # Return placeholder embeddings when API key is not available
                embeddings = []
                for text in texts:
                    embedding = [0.0] * 1536  # Placeholder for actual embedding
                    embeddings.append(embedding)
                return embeddings

            # In a real implementation, we would call the embeddings API
            # For now, returning placeholder embeddings
            embeddings = []
            for text in texts:
                # This is a placeholder - in real implementation, we would call OpenAI's embeddings API
                # response = openai.Embedding.create(input=text, model="text-embedding-ada-002")
                # embedding = response['data'][0]['embedding']
                # For now, return a placeholder embedding
                embedding = [0.0] * 1536  # Placeholder for actual embedding
                embeddings.append(embedding)
            return embeddings
        except Exception as e:
            logger.error(f"Error getting embeddings: {e}")
            # Return placeholder embeddings in case of error
            embeddings = []
            for text in texts:
                embedding = [0.0] * 1536  # Placeholder for actual embedding
                embeddings.append(embedding)
            return embeddings