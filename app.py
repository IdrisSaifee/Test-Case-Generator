"""Streamlit UI for Test Case Generator"""

import streamlit as st
import pandas as pd
from test_generator import (
    generate_test_cases,
    format_as_gherkin,
    format_as_plain_text,
    export_to_csv,
    export_to_excel,
    create_dataframe,
)
from config import OUTPUT_FORMATS
import os
from datetime import datetime

# Page config
st.set_page_config(
    page_title="AI Test Case Generator",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .stButton > button {
        width: 100%;
        height: 2.5rem;
        background-color: #FF6B35;
        color: white;
        font-weight: bold;
        border-radius: 0.5rem;
    }
    .stButton > button:hover {
        background-color: #FF5722;
    }
    .export-button {
        background-color: #4CAF50;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Header
st.title("🧪 AI Test Case Generator")
st.markdown("**Auto-generate structured test cases from user stories using GPT-4o**")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        help="Your OpenAI API key (gpt-4o required)"
    )
    
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
    
    st.markdown("---")
    
    output_format = st.selectbox(
        "Output Format",
        options=list(OUTPUT_FORMATS.keys()),
        help="Choose how to format the generated test cases"
    )
    
    st.markdown("---")
    st.subheader("📖 Sample User Story")
    st.info(
        """
        **Example:** As a user, I want to search for products by category so that I can find relevant items quickly.
        
        **Acceptance Criteria:**
        - Search should filter results by selected category
        - Results should display within 2 seconds
        - No results message for empty categories
        """
    )

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Input User Story")
    user_story = st.text_area(
        "Paste your user story or feature description",
        placeholder="As a [user role], I want to [action] so that [benefit]...",
        height=250,
        label_visibility="collapsed"
    )

with col2:
    st.subheader("📊 Generated Test Cases")
    
    if "test_cases" not in st.session_state:
        st.session_state.test_cases = None
    if "last_user_story" not in st.session_state:
        st.session_state.last_user_story = None

# Generate button
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    if st.button("🚀 Generate Test Cases", key="generate_btn"):
        if not api_key:
            st.error("❌ Please enter your OpenAI API key in the sidebar")
        elif not user_story.strip():
            st.error("❌ Please enter a user story")
        else:
            with st.spinner("🤖 Generating test cases with GPT-4o..."):
                try:
                    test_cases = generate_test_cases(user_story)
                    st.session_state.test_cases = test_cases
                    st.session_state.last_user_story = user_story
                    st.success(f"✅ Generated {len(test_cases)} test cases!")
                except ValueError as e:
                    st.error(f"❌ Error: {str(e)}")
                except Exception as e:
                    st.error(f"❌ API Error: {str(e)}")

# Display results
if st.session_state.test_cases:
    st.markdown("---")
    st.subheader("📋 Test Cases")
    
    # Tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Table View", "📖 Gherkin Format", "📄 Plain English", "💾 Export"])
    
    with tab1:
        st.markdown("### Table View")
        df = create_dataframe(st.session_state.test_cases)
        st.dataframe(df, use_container_width=True, height=400)
    
    with tab2:
        st.markdown("### Gherkin/BDD Format")
        gherkin_output = "Feature: Generated Test Cases\n\n"
        for test_case in st.session_state.test_cases:
            gherkin_output += format_as_gherkin(test_case) + "\n\n"
        
        st.code(gherkin_output, language="gherkin")
        
        if st.button("📋 Copy Gherkin to Clipboard", key="copy_gherkin"):
            st.write("✅ Ready to copy - use browser's copy feature")
    
    with tab3:
        st.markdown("### Plain English Format")
        for i, test_case in enumerate(st.session_state.test_cases, 1):
            with st.expander(f"**{test_case.get('test_case_id', 'TC' + str(i).zfill(3))}** - {test_case.get('title', 'Test Case')}"):
                st.text(format_as_plain_text(test_case))
    
    with tab4:
        st.markdown("### Export Options")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📥 Download CSV", key="download_csv"):
                filename = f"test_cases_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
                try:
                    export_to_csv(st.session_state.test_cases, filename)
                    with open(filename, "rb") as f:
                        st.download_button(
                            label="Download CSV",
                            data=f,
                            file_name=filename,
                            mime="text/csv"
                        )
                    st.success(f"✅ CSV exported: {filename}")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
        
        with col2:
            if st.button("📥 Download Excel", key="download_excel"):
                filename = f"test_cases_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
                try:
                    export_to_excel(st.session_state.test_cases, filename)
                    with open(filename, "rb") as f:
                        st.download_button(
                            label="Download Excel",
                            data=f,
                            file_name=filename,
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                        )
                    st.success(f"✅ Excel exported: {filename}")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
        
        with col3:
            if st.button("📋 Copy All as JSON", key="copy_json"):
                import json
                json_output = json.dumps(st.session_state.test_cases, indent=2)
                st.code(json_output, language="json")

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("📚 [GitHub](https://github.com/yourusername/test-case-generator)")
with col2:
    st.markdown("🐛 [Report Issues](https://github.com/yourusername/test-case-generator/issues)")
with col3:
    st.markdown("⭐ [Star on GitHub](https://github.com/yourusername/test-case-generator)")
