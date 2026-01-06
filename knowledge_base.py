"""Data management and knowledge base module."""
import os
import json

DATA_FILE = "data/quiz_data.json"

class KnowledgeBase:
    """Manages the local knowledge base for Q&A."""

    def __init__(self):
        self.data = self.load()

    def load(self):
        """Load quiz data from file."""
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading knowledge base: {e}")
                return []
        return []

    def find_answer(self, question):
        """Find best matching answer in knowledge base using similarity scoring."""
        q = question.lower().strip()
        best_match = None
        highest_score = 0

        for item in self.data:
            if 'question' not in item or 'answer' not in item:
                continue

            kb_question = item["question"].lower().strip()
            score = self._calculate_similarity(q, kb_question)

            if score > highest_score:
                highest_score = score
                best_match = item["answer"]

        if highest_score >= 40:
            return best_match
        
        subject = self.detect_subject(q)
        if subject:
            subject_answers = []
            for item in self.data:
                if item.get('topic', '').lower() == subject.lower():
                    subject_answers.append(item)

            if subject_answers:
                return self._get_subject_summary(subject)

        return None

    def _is_math_related(self, text):
        """Check if text is related to math."""
        math_keywords = [
            "math", "maths", "mathematics", "algebra", "geometry", "calculus",
            "equation", "formula", "trigonometry", "arithmetic", "statistics",
            "probability", "function", "number", "addition", "subtraction",
            "multiplication", "division", "algebraic", "geometric", "pi",
            "pythagorean", "quadratic", "prime", "fibonacci", "derivative",
            "integral", "limit", "sine", "cosine", "tangent", "angle", "shape"
        ]
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in math_keywords)

    def _get_math_summary(self, math_answers):
        """Generate a summary of available math content."""
        return "I found several math resources in my knowledge base. Here are some key math concepts I can help with:\n\n" + \
               "• Pythagorean theorem - relationship in right triangles\n" + \
               "• Pi (π) - ratio of circle's circumference to diameter\n" + \
               "• Algebra - symbolic mathematics and equations\n" + \
               "• Calculus - study of continuous change\n" + \
               "• Prime numbers - natural numbers greater than 1 with no divisors other than 1 and themselves\n" + \
               "• Geometry - properties and relations of points, lines, surfaces\n" + \
               "• Fibonacci numbers - sequence where each number is sum of two preceding ones\n" + \
               "• Quadratic equations - second-degree polynomial equations\n\n" + \
               "Ask me about any specific math topic for detailed information!"

    def _get_subject_summary(self, subject):
        """Generate a summary of available content for a specific subject."""
        if subject.lower() == "mathematics":
            return self._get_math_summary([])
        elif subject.lower() == "history":
            return "I found several history resources in my knowledge base. Here are some key history topics I can help with:\n\n" + \
                   "• Wars and conflicts - major historical battles and their impacts\n" + \
                   "• Countries and continents - geography and political divisions\n" + \
                   "• Leaders and figures - important historical personalities\n" + \
                   "• Capitals and cities - major urban centers and their significance\n" + \
                   "• Ancient civilizations - early human societies and cultures\n" + \
                   "• Medieval periods - middle ages and feudal systems\n" + \
                   "• Revolutions - major political and social changes\n" + \
                   "• Empires and dynasties - large political entities and ruling families\n\n" + \
                   "Ask me about any specific historical event, person, or period for detailed information!"
        elif subject.lower() == "science":
            return "I found several science resources in my knowledge base. Here are some key science topics I can help with:\n\n" + \
                   "• Photosynthesis - how plants convert light energy to chemical energy\n" + \
                   "• States of matter - solid, liquid, gas, and plasma\n" + \
                   "• Theory of relativity - Einstein's revolutionary physics concepts\n" + \
                   "• DNA structure - the molecule of life and genetic information\n" + \
                   "• Periodic table - organization of chemical elements\n" + \
                   "• Newton's laws of motion - fundamental principles of physics\n" + \
                   "• Water cycle - Earth's water movement and recycling\n" + \
                   "• Cellular respiration - how cells generate energy\n\n" + \
                   "Ask me about any specific scientific concept or process for detailed information!"
        else:
            return f"I have resources available for {subject}. Ask me about specific topics within this subject for more detailed information!"

    def _calculate_similarity(self, q1, q2):
        """Calculate similarity score between two questions (0-100)."""
        if q1 == q2:
            return 100

        if q1 in q2 or q2 in q1:
            return 80

        words1 = set(q1.split())
        words2 = set(q2.split())

        intersection = words1.intersection(words2)
        if not intersection:
            return 0

        union = words1.union(words2)
        jaccard = len(intersection) / len(union)

        containment_score = 0
        if words1.issubset(words2):
            containment_score = 30
        elif words2.issubset(words1):
            containment_score = 20

        content_words = [w for w in intersection if len(w) > 2]
        content_ratio = len(content_words) / max(1, len(words1))

        return jaccard * 50 + containment_score + content_ratio * 30

    def detect_subject(self, question):
        """Detect subject based on keywords."""
        q_lower = question.lower()
        subject_keywords = {
            "English": ["tense", "grammar", "sentence", "english", "verb", "adjective", "adverb", "writing", "essay",
                      "literature", "punctuation", "pronoun", "noun", "spelling", "phonics", "vocabulary", "comprehension"],
            "Science": ["science", "biology", "chemistry", "physics", "atom", "photosynthesis", "energy", "experiment",
                       "cell", "molecule", "gravity", "evolution", "ecosystem", "periodic", "element", "reaction", "force"],
            "History": ["history", "geography", "war", "country", "continent", "leader", "capital", "ancient",
                       "medieval", "revolution", "civilization", "empire", "monarch", "president", "dynasty", "era", "battle"],
            "Computers": ["computer", "software", "hardware", "cpu", "internet", "data", "program", "coding",
                         "algorithm", "programming", "database", "network", "security", "ai", "machine", "learning", "system", "code"],
            "Mathematics": ["maths", "mathematics", "algebra", "geometry", "calculus", "equation", "formula",
                           "trigonometry", "arithmetic", "statistics", "probability", "function", "number"],
        }

        for subject, keywords in subject_keywords.items():
            if any(keyword in q_lower for keyword in keywords):
                return subject
        return None
