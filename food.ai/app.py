# app.py - Enhanced with Document Loading (Grok/xAI API)
import os
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from openai import OpenAI
from knowledge_base import NutritionKnowledgeBase, NUTRITION_SOURCES

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)
GROK_MODEL = "llama-3.3-70b-versatile"


# Configure Streamlit page
st.set_page_config(
    page_title="Food Nutrition Helper - Knowledge Enhanced",
    layout="wide"
)

# Initialize knowledge base in session state
if "knowledge_base" not in st.session_state:
    st.session_state.knowledge_base = NutritionKnowledgeBase()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! I'm your enhanced food nutrition helper powered by Grok, with access to nutrition documents and food science research! Upload PDFs or let me fetch nutrition articles to get source-backed answers. What would you like to learn about?"
        }
    ]

def create_knowledge_enhanced_prompt(user_question: str, relevant_docs: list) -> tuple:
    """Create a prompt that includes relevant document context"""

    context = ""
    sources_used = []

    if relevant_docs:
        context = "\n\nRELEVANT NUTRITION KNOWLEDGE:\n"
        for i, doc in enumerate(relevant_docs, 1):
            context += f"\nSource {i} ({doc['source']}):\n{doc['content']}\n"
            sources_used.append(doc['source'])

    system_prompt = (
        "You are a helpful food and nutrition expert. "
        "Answer the user's question using your knowledge and the provided nutrition documents. "
        "When using information from provided sources, cite them like: "
        "'According to [Source Name]...' or 'The [Document Name] indicates...'. "
        "Be educational, accurate, and encouraging. "
        "Suggest related food, nutrition, and healthy eating topics the user might want to explore."
    )

    user_prompt = f"""USER QUESTION: {user_question}
{context}

Please provide a helpful, accurate response that:
1. Answers the user's question thoroughly
2. References the provided sources when relevant
3. Cites specific source names when using information from documents
4. Is educational and encouraging
5. Suggests related topics they might want to explore
"""

    return system_prompt, user_prompt, sources_used


def call_grok(system_prompt: str, user_prompt: str) -> str:
    """Call the Grok API and return the response text"""
    response = client.chat.completions.create(
        model=GROK_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )
    return response.choices[0].message.content


def display_knowledge_base_sidebar():
    """Display knowledge base management in sidebar"""
    with st.sidebar:
        st.markdown("## 📚 Nutrition Knowledge Base")

        stats = st.session_state.knowledge_base.get_document_stats()

        if stats["total_chunks"] > 0:
            st.success(f"📊 Loaded: {stats['total_chunks']} chunks from {stats['sources']} sources")
            with st.expander("📋 Loaded Sources"):
                for source in stats["source_list"]:
                    st.write(f"• {source}")
        else:
            st.info("No nutrition documents loaded yet. Add some below!")

        st.markdown("### 📄 Upload PDF Documents")
        uploaded_file = st.file_uploader(
            "Upload food guides, nutrition studies, or dietary reports.",
            type=['pdf'],
            help="Upload nutrition guides, food science papers, or diet reports"
        )

        if uploaded_file is not None:
            os.makedirs("documents", exist_ok=True)
            file_path = os.path.join("documents", uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getvalue())

            with st.spinner(f"Processing {uploaded_file.name}..."):
                documents = st.session_state.knowledge_base.load_pdf(file_path, uploaded_file.name)
                if documents:
                    st.success(f"✅ Loaded {len(documents)} chunks from {uploaded_file.name}")
                    st.rerun()

        st.markdown("### 🌐 Load Web Articles")
        st.markdown("#### Quick Add Nutrition Sources:")
        selected_source = st.selectbox(
            "Choose a nutrition source",
            [""] + list(NUTRITION_SOURCES.keys())
        )

        if st.button("📥 Load Selected Source") and selected_source:
            with st.spinner(f"Loading {selected_source}..."):
                url = NUTRITION_SOURCES[selected_source]
                documents = st.session_state.knowledge_base.load_web_article(url, selected_source)
                if documents:
                    st.success(f"✅ Loaded {len(documents)} chunks from {selected_source}")
                    st.rerun()

        st.markdown("#### Add Custom Article:")
        custom_url = st.text_input("Enter article URL")
        custom_name = st.text_input("Source name (optional)")

        if st.button("📥 Load Custom Article") and custom_url:
            with st.spinner("Loading article..."):
                documents = st.session_state.knowledge_base.load_web_article(
                    custom_url,
                    custom_name if custom_name else None
                )
                if documents:
                    st.success(f"✅ Loaded {len(documents)} chunks")
                    st.rerun()

        if st.button("🗑️ Clear Knowledge Base"):
            st.session_state.knowledge_base = NutritionKnowledgeBase()
            st.success("Knowledge base cleared!")
            st.rerun()


def friendly_wrap_with_sources(raw_text: str, sources_used: list) -> str:
    """Enhanced friendly wrapper that includes source information"""
    sources_section = ""
    if sources_used:
        unique_sources = list(set(sources_used))
        sources_section = "\n\n📚 **Sources used in this response:**\n"
        for source in unique_sources:
            sources_section += f"• {source}\n"

    return (
        f"Great question! 🌱\n\n{raw_text.strip()}{sources_section}\n\n"
        "Would you like me to elaborate on any part of this, or do you have other nutrition questions?"
    )


def display_messages():
    """Display all messages in the chat"""
    for msg in st.session_state.messages:
        author = "user" if msg["role"] == "user" else "assistant"
        with st.chat_message(author):
            st.write(msg["content"])


# Create main layout
col1, col2 = st.columns([2, 1])

with col1:
    st.title("🍏 Food Nutrition Helper")
    st.subheader("Enhanced with Nutrition Knowledge — Powered by Grok!")

    display_messages()

    prompt = st.chat_input("Ask me about food, nutrients, diets, or healthy eating...")

    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            placeholder = st.empty()

            with st.spinner("Searching nutrition knowledge base..."):
                relevant_docs = st.session_state.knowledge_base.search_documents(prompt, max_results=3)

            if relevant_docs:
                placeholder.write("🔍 Found relevant nutrition documents, generating response...")
            else:
                placeholder.write("🤔 Thinking... (no specific nutrition documents found, using general knowledge)")

            try:
                system_prompt, user_prompt, sources_used = create_knowledge_enhanced_prompt(prompt, relevant_docs)
                answer = call_grok(system_prompt, user_prompt)
                friendly_answer = friendly_wrap_with_sources(answer, sources_used)

            except Exception as e:
                friendly_answer = f"I'm sorry, I encountered an error: {e}. Please try asking your question again."

            placeholder.write(friendly_answer)
            st.session_state.messages.append({"role": "assistant", "content": friendly_answer})

            if relevant_docs:
                with st.expander(f"📄 View {len(relevant_docs)} relevant document excerpts"):
                    for i, doc in enumerate(relevant_docs, 1):
                        st.markdown(f"**Source {i}: {doc['source']}** (Score: {doc['relevance_score']})")
                        st.markdown(f"```\n{doc['content'][:300]}...\n```")
                        st.markdown("---")

with col2:
    display_knowledge_base_sidebar()

# Footer
st.markdown("---")
stats = st.session_state.knowledge_base.get_document_stats()
st.markdown(
    f"💡 **Nutrition Knowledge Enhanced**: {stats['total_chunks']} document chunks loaded from {stats['sources']} nutrition sources"
)