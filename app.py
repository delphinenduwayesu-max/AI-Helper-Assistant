"""Streamlit-based AI Study Assistant application."""
import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from ai_engine import GeminiAI
from knowledge_base import KnowledgeBase

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stChatMessage {
        background-color: white;
        border-radius: 10px;
        padding: 15px;
        margin-bottom: 10px;
    }
    .ai-response {
        background-color: #f0f8ff;
        border-left: 4px solid #007bff;
        padding: 10px;
        border-radius: 5px;
    }
    .cache-indicator {
        background-color: #ffc107;
        color: black;
        padding: 5px 10px;
        border-radius: 3px;
        font-size: 12px;
        margin-bottom: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables."""
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "ai_enabled" not in st.session_state:
        st.session_state.ai_enabled = True

    if "selected_subject" not in st.session_state:
        st.session_state.selected_subject = "All Subjects"

    if "ai_engine" not in st.session_state:
        st.session_state.ai_engine = GeminiAI()

    if "knowledge_base" not in st.session_state:
        st.session_state.knowledge_base = KnowledgeBase()

def get_answer(question, ai_enabled, ai_engine, kb):
    """Get answer from AI (primary) with KB supplemental info."""
    question_lower = question.lower().strip()

    if ai_enabled and ai_engine.is_configured():
        ai_answer = ai_engine.get_answer(question)
        if ai_answer:
            kb_answer = kb.find_answer(question)
            if kb_answer and kb_answer not in ai_answer:
                return f"🤖 **AI Answer:**\n{ai_answer}\n\n📚 **Supplemental Info:**\n{kb_answer}", "ai"
            return f"🤖 **AI Answer:**\n{ai_answer}", "ai"

    kb_answer = kb.find_answer(question)
    if kb_answer:
        return f"📚 **From Knowledge Base:**\n{kb_answer}", "kb"

    return "I couldn't find a specific answer. Try rephrasing your question or providing more context.", "fallback"

def main():
    """Main Streamlit app."""
    initialize_session_state()

    col1, col2 = st.columns([3, 1])
    with col1:
        st.title("🤖 AI Study Assistant")
        st.markdown("*Get instant answers to your questions with AI and knowledge base support*")

    with col2:
        st.session_state.ai_enabled = st.toggle(
            "Enable AI",
            value=st.session_state.ai_enabled,
            help="Toggle between AI responses and knowledge base only"
        )

        if st.session_state.ai_enabled:
            if st.session_state.ai_engine.is_configured():
                st.success("✓ AI Ready")
            else:
                st.warning("⚠ API Key Missing")
        else:
            st.info("ℹ KB Only")

    with st.sidebar:
        st.header("📋 Settings")

        st.session_state.selected_subject = st.selectbox(
            "📚 Subject (optional context)",
            ["All Subjects", "English", "Science", "History", "Computers", "Mathematics"],
            help="This helps with search filtering but AI answers all subjects"
        )

        st.subheader("🔐 API Status")
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key:
            st.success("Gemini API configured")
        else:
            st.error("Gemini API key not configured")
            st.info("""
            **To enable AI answers:**
            1. Get an API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
            2. Set environment variable: `GEMINI_API_KEY=your_key`
            3. Or create `.env` file with: `GEMINI_API_KEY=your_key`
            """)

        st.subheader("📊 Statistics")
        st.metric("Questions Asked", len(st.session_state.messages) // 2)
        st.metric("Knowledge Base Size", len(st.session_state.knowledge_base.data))

        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = []
            st.rerun()

    if not st.session_state.messages:
        st.info("Welcome to AI Study Assistant! Ask me any question about English, Science, History, Computers, or Math.")

    st.subheader("💬 Chat")
    chat_container = st.container()

    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"], avatar=message.get("avatar")):
                if message.get("source"):
                    if message["source"] == "ai":
                        st.markdown('<div class="cache-indicator">🤖 AI Response</div>', unsafe_allow_html=True)
                    elif message["source"] == "kb":
                        st.markdown('<div class="cache-indicator">📚 Knowledge Base</div>', unsafe_allow_html=True)
                    elif message["source"] == "math" or message["source"] == "subject_help":
                        st.markdown('<div class="cache-indicator">📚 Subject Help</div>', unsafe_allow_html=True)
                st.markdown(message["content"])

    st.subheader("❓ Ask a Question")

    col1, col2 = st.columns([4, 1])
    with col1:
        user_input = st.text_input(
            "Your question:",
            placeholder="Ask me anything about English, Science, History, Computers, or Math...",
            key="user_input"
        )

    with col2:
        send_button = st.button("➤ Send", use_container_width=True)

    if send_button and user_input:
        st.session_state.messages.append({
            "role": "user",
            "content": user_input,
            "avatar": "👤"
        })

        with st.spinner("🤔 Thinking..."):
            answer, source = get_answer(
                user_input,
                st.session_state.ai_enabled,
                st.session_state.ai_engine,
                st.session_state.knowledge_base
            )

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "source": source,
            "avatar": "🤖"
        })

        st.rerun()

if __name__ == "__main__":
    main()

