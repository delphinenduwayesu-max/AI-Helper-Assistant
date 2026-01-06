"""AI API interaction module for Gemini."""
import os
import time
import hashlib

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class GeminiCache:
    """Simple in-memory cache for Gemini responses."""

    def __init__(self):
        self.cache = {}

    def get_key(self, question):
        """Generate cache key from question."""
        return hashlib.md5(question.lower().strip().encode()).hexdigest()

    def get(self, question):
        """Get cached answer for question."""
        key = self.get_key(question)
        return self.cache.get(key)

    def set(self, question, answer):
        """Cache an answer for a question."""
        key = self.get_key(question)
        self.cache[key] = answer

    def has(self, question):
        """Check if question is cached."""
        key = self.get_key(question)
        return key in self.cache


class GeminiAI:
    """Handles interaction with Google Gemini API."""

    def __init__(self):
        self.cache = GeminiCache()
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model = "gemini-2.5-flash"

    def is_configured(self):
        """Check if API key is set."""
        return bool(self.api_key)

    def get_answer(self, question):
        """Get AI answer for a question with caching and retry logic."""
        if self.cache.has(question):
            print(f"[CACHE HIT] Using cached answer for: {question[:50]}...")
            return self.cache.get(question)

        try:
            import google.generativeai as genai

            if not self.api_key:
                return "AI service unavailable: Gemini API key not set. Set GEMINI_API_KEY in your environment."

            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel(self.model)
            prompt = self._create_prompt(question)
            answer = self._call_with_retry(model, prompt)

            if answer:
                self.cache.set(question, answer)

            return answer

        except ImportError:
            return None
        except Exception as e:
            print(f"Gemini API error: {str(e)}")
            return None

    def _create_prompt(self, question):
        """Create optimized prompt for educational Q&A."""
        return f"""You are an expert educational AI assistant. Answer the following question comprehensively, regardless of the subject area.

Your response should:
1. Address the specific question asked
2. Provide clear, accurate information
3. Use educational language appropriate for students
4. Include relevant examples when helpful
5. Structure the answer logically

Question: {question}

Answer directly and completely, covering all aspects of the question."""

    def _call_with_retry(self, model, prompt, max_retries=3, retry_delay=2):
        """Call API with exponential backoff retry logic."""
        import google.generativeai as genai

        for attempt in range(max_retries):
            try:
                response = model.generate_content(
                    contents=prompt,
                    generation_config={
                        "temperature": 0.7,
                        "max_output_tokens": 1024,
                    }
                )

                if response.text:
                    return response.text.strip()
                return None

            except Exception as e:
                error_str = str(e)

                if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
                    if attempt < max_retries - 1:
                        wait_time = retry_delay * (2 ** attempt)
                        print(f"Rate limited. Retrying in {wait_time}s... (Attempt {attempt + 1}/{max_retries})")
                        time.sleep(wait_time)
                        continue
                    else:
                        print(f"Gemini API rate limit exceeded after {max_retries} retries.")
                        return None
                else:
                    print(f"Gemini API error: {error_str}")
                    return None
