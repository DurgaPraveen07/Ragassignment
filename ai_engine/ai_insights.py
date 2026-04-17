"""
AI Insights Generator using LM Studio

This module generates AI-powered insights (summary and genre classification)
for book descriptions using a local LLM via LM Studio.

Uses the OpenAI Python library pointed at LM Studio's OpenAI-compatible API.

Requirements:
    - LM Studio running at http://localhost:1234
    - OpenAI Python library (pip install openai)

Usage:
    insights = AIInsights()
    result = insights.generate_insights("Book description text...")
    
    # Or use individual methods
    summary = insights.generate_summary("Book description...")
    genre = insights.generate_genre("Book description...")
"""

import logging
import json
from typing import Dict, Optional, Tuple
from openai import OpenAI, APIError, APIConnectionError, RateLimitError

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AIInsights:
    """
    Generate AI-powered insights for books using LM Studio.
    
    Attributes:
        base_url: LM Studio API endpoint (default: http://localhost:1234/v1)
        model: Model name for LM Studio (can be any string, LM Studio ignores it)
        api_key: API key for LM Studio (optional, can be dummy string)
        temperature: Model temperature for creativity (0.0-1.0)
        max_tokens: Maximum tokens for responses
    """
    
    # Prompts for AI processing
    SUMMARY_PROMPT_TEMPLATE = """You are a professional book summarizer. Read the following book description and generate a concise 2-3 sentence summary capturing the essence, main theme, and key appeal of the book.

Description: {description}

Summary:"""

    GENRE_PROMPT_TEMPLATE = """You are a professional book categorizer. Analyze the following book description and classify it into ONE primary genre from this list: Fiction, Non-Fiction, Mystery, Thriller, Romance, Science Fiction, Fantasy, Historical, Biography, Self-Help, Psychology, Technology, Business, History, Philosophy, or Other.

Description: {description}

Return ONLY the genre name, nothing else."""

    COMBINED_PROMPT_TEMPLATE = """You are a professional book analyzer. Analyze the following book description and provide:
1. A concise 2-3 sentence summary
2. The primary genre (choose from: Fiction, Non-Fiction, Mystery, Thriller, Romance, Science Fiction, Fantasy, Historical, Biography, Self-Help, Psychology, Technology, Business, History, Philosophy, Other)

Description: {description}

Respond in this exact JSON format:
{{
    "summary": "Your summary here",
    "genre": "Genre name"
}}"""
    
    def __init__(
        self,
        base_url: str = 'http://localhost:1234/v1',
        model: str = 'local-model',
        api_key: str = 'not-needed',
        temperature: float = 0.7,
        max_tokens: int = 512
    ):
        """
        Initialize AIInsights with LM Studio connection.
        
        Args:
            base_url: LM Studio API endpoint
            model: Model identifier (LM Studio doesn't validate this)
            api_key: API key (can be dummy string for local LM Studio)
            temperature: Creativity level (0.0 = deterministic, 1.0 = creative)
            max_tokens: Maximum response length
        """
        self.base_url = base_url
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        
        # Initialize OpenAI client pointing to LM Studio
        self.client = OpenAI(
            base_url=base_url,
            api_key=api_key
        )
        
        logger.info(f"AIInsights initialized with LM Studio at {base_url}")
    
    def _validate_connection(self) -> bool:
        """
        Test connection to LM Studio.
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            # Simple test to verify LM Studio is running
            response = self.client.models.list()
            logger.info("Successfully connected to LM Studio")
            return True
        
        except APIConnectionError as e:
            logger.error(f"Cannot connect to LM Studio at {self.base_url}: {e}")
            return False
        
        except Exception as e:
            logger.error(f"Error testing LM Studio connection: {e}")
            return False
    
    def _call_llm(self, prompt: str, temperature: Optional[float] = None) -> str:
        """
        Call LM Studio LLM with a prompt.
        
        Args:
            prompt: The prompt to send to the model
            temperature: Optional temperature override
            
        Returns:
            Model response text
            
        Raises:
            APIConnectionError: If cannot connect to LM Studio
            APIError: If LM Studio returns an error
        """
        if temperature is None:
            temperature = self.temperature
        
        try:
            logger.debug(f"Calling LLM with prompt: {prompt[:100]}...")
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ],
                temperature=temperature,
                max_tokens=self.max_tokens,
                stream=False
            )
            
            # Extract response text
            result = response.choices[0].message.content.strip()
            logger.debug(f"LLM response: {result[:100]}...")
            
            return result
        
        except APIConnectionError as e:
            logger.error(f"Connection error to LM Studio: {e}")
            raise
        
        except RateLimitError as e:
            logger.error(f"Rate limit exceeded: {e}")
            raise
        
        except APIError as e:
            logger.error(f"LM Studio API error: {e}")
            raise
        
        except Exception as e:
            logger.error(f"Unexpected error calling LLM: {e}")
            raise
    
    def generate_summary(
        self,
        description: str,
        max_retries: int = 2
    ) -> Optional[str]:
        """
        Generate a concise summary of the book description.
        
        Args:
            description: Book description text
            max_retries: Number of retry attempts on failure
            
        Returns:
            Generated summary or None if failed
        """
        if not description or len(description.strip()) < 10:
            logger.warning("Description too short or empty")
            return None
        
        prompt = self.SUMMARY_PROMPT_TEMPLATE.format(description=description)
        
        for attempt in range(max_retries):
            try:
                summary = self._call_llm(prompt, temperature=0.5)
                
                if summary and len(summary) > 10:
                    logger.info("Successfully generated summary")
                    return summary
                
                logger.warning(f"Invalid summary generated, retrying... (Attempt {attempt + 1})")
            
            except (APIConnectionError, APIError) as e:
                logger.error(f"Attempt {attempt + 1} failed: {e}")
                if attempt == max_retries - 1:
                    logger.error("Max retries reached for summary generation")
                    return None
        
        return None
    
    def generate_genre(
        self,
        description: str,
        max_retries: int = 2
    ) -> Optional[str]:
        """
        Classify the book into a genre.
        
        Args:
            description: Book description text
            max_retries: Number of retry attempts on failure
            
        Returns:
            Classified genre or None if failed
        """
        if not description or len(description.strip()) < 10:
            logger.warning("Description too short or empty")
            return None
        
        prompt = self.GENRE_PROMPT_TEMPLATE.format(description=description)
        valid_genres = [
            'Fiction', 'Non-Fiction', 'Mystery', 'Thriller', 'Romance',
            'Science Fiction', 'Fantasy', 'Historical', 'Biography',
            'Self-Help', 'Psychology', 'Technology', 'Business',
            'History', 'Philosophy', 'Other'
        ]
        
        for attempt in range(max_retries):
            try:
                genre = self._call_llm(prompt, temperature=0.2)
                genre = genre.strip().strip('"\'')
                
                # Validate genre
                for valid_genre in valid_genres:
                    if valid_genre.lower() in genre.lower():
                        logger.info(f"Successfully classified genre: {valid_genre}")
                        return valid_genre
                
                # If no exact match, return the first word or default
                first_word = genre.split()[0] if genre else 'Other'
                logger.warning(f"Genre '{genre}' not in standard list, returning: {first_word}")
                return first_word if first_word in valid_genres else 'Other'
            
            except (APIConnectionError, APIError) as e:
                logger.error(f"Attempt {attempt + 1} failed: {e}")
                if attempt == max_retries - 1:
                    logger.error("Max retries reached for genre generation")
                    return None
        
        return None
    
    def generate_insights(
        self,
        description: str
    ) -> Dict[str, Optional[str]]:
        """
        Generate both summary and genre classification in one call (faster).
        
        Args:
            description: Book description text
            
        Returns:
            Dictionary with 'summary' and 'genre' keys
        """
        if not description or len(description.strip()) < 10:
            logger.warning("Description too short or empty")
            return {
                'summary': None,
                'genre': None
            }
        
        try:
            prompt = self.COMBINED_PROMPT_TEMPLATE.format(description=description)
            response = self._call_llm(prompt, temperature=0.5)
            
            # Parse JSON response
            result = json.loads(response)
            logger.info("Successfully generated combined insights")
            
            return {
                'summary': result.get('summary'),
                'genre': result.get('genre', 'Other')
            }
        
        except json.JSONDecodeError:
            logger.warning("Failed to parse JSON response, falling back to individual methods")
            return {
                'summary': self.generate_summary(description),
                'genre': self.generate_genre(description)
            }
        
        except (APIConnectionError, APIError) as e:
            logger.error(f"Error generating combined insights: {e}")
            return {
                'summary': None,
                'genre': None
            }
    
    def process_book_description(
        self,
        title: str,
        description: str
    ) -> Dict[str, Optional[str]]:
        """
        Process a complete book description and generate insights.
        
        Args:
            title: Book title
            description: Book description
            
        Returns:
            Dictionary with title, summary, and genre
        """
        logger.info(f"Processing book: {title}")
        
        insights = self.generate_insights(description)
        
        result = {
            'title': title,
            'description': description,
            'summary': insights.get('summary'),
            'genre': insights.get('genre', 'Other')
        }
        
        logger.info(f"Processing complete for: {title}")
        return result


# Example usage
if __name__ == '__main__':
    # Initialize AI Insights
    ai_insights = AIInsights(
        base_url='http://localhost:1234/v1',
        model='local-model',
        temperature=0.7,
        max_tokens=512
    )
    
    # Test connection
    if not ai_insights._validate_connection():
        print("Error: Cannot connect to LM Studio. Make sure it's running at http://localhost:1234")
        exit(1)
    
    # Example description
    example_description = """
    This gripping thriller follows Sarah, a detective who discovers a conspiracy 
    that goes to the highest levels of government. As she uncovers dark secrets,
    she realizes that trusting the wrong person could cost her life. With time 
    running out and danger closing in, Sarah must use all her wits to expose the 
    truth before it's too late.
    """
    
    print("=" * 60)
    print("EXAMPLE: Generating Insights")
    print("=" * 60)
    
    # Generate summary
    print("\n1. Generating Summary...")
    summary = ai_insights.generate_summary(example_description)
    print(f"Summary: {summary}")
    
    # Generate genre
    print("\n2. Generating Genre...")
    genre = ai_insights.generate_genre(example_description)
    print(f"Genre: {genre}")
    
    # Generate both insights at once
    print("\n3. Generating Combined Insights...")
    insights = ai_insights.generate_insights(example_description)
    print(f"Combined Results:")
    print(f"  Summary: {insights['summary']}")
    print(f"  Genre: {insights['genre']}")
    
    # Process complete book
    print("\n4. Processing Complete Book...")
    result = ai_insights.process_book_description(
        "The Conspiracy",
        example_description
    )
    print(f"Processed Book:")
    print(f"  Title: {result['title']}")
    print(f"  Summary: {result['summary']}")
    print(f"  Genre: {result['genre']}")
