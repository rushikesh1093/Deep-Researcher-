"""
Deep Researcher Agent - Modern Web Interface
A clean, modern Streamlit application for the Deep Researcher Agent
"""

import streamlit as st
import os
import sys
import tempfile
import json
import re
from pathlib import Path
from datetime import datetime
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import List, Dict, Any

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from advanced_researcher import AdvancedDeepResearcher
from config import create_directories, get_env_config

# Page configuration
st.set_page_config(
    page_title="Deep Researcher Agent",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .sub-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #2c3e50;
        margin: 1.5rem 0 1rem 0;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.5rem;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    
    .success-message {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    
    .error-message {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    
    .info-message {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    
    .research-result {
        background-color: #f8f9fa;
        border-left: 4px solid #007bff;
        padding: 1.5rem;
        margin: 1rem 0;
        border-radius: 0 8px 8px 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    
    .confidence-bar {
        background: linear-gradient(90deg, #ff6b6b 0%, #ffd93d 50%, #6bcf7f 100%);
        height: 8px;
        border-radius: 4px;
        margin: 0.5rem 0;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
        border-right: 1px solid #dee2e6;
    }
    
    .sidebar .sidebar-content .block-container {
        padding-top: 1rem;
    }
    
    .sidebar .stMarkdown h3 {
        color: #2c3e50;
        font-size: 1.1rem;
        margin-bottom: 0.5rem;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.25rem;
    }
    
    .sidebar .stButton > button {
        font-size: 0.9rem;
        padding: 0.4rem 0.8rem;
        margin-bottom: 0.5rem;
    }
    
    .sidebar .stFileUploader > div {
        border: 2px dashed #3498db;
        border-radius: 8px;
        padding: 1rem;
        background-color: #f8f9fa;
        transition: all 0.3s ease;
    }
    
    .sidebar .stFileUploader > div:hover {
        border-color: #2980b9;
        background-color: #e3f2fd;
    }
    
    .follow-up-question {
        background: linear-gradient(135deg, #e3f2fd 0%, #f3e5f5 100%);
        border: 1px solid #bbdefb;
        border-radius: 8px;
        padding: 0.75rem;
        margin: 0.5rem 0;
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .follow-up-question:hover {
        background: linear-gradient(135deg, #bbdefb 0%, #e1bee7 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    .stButton > button {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    
    .file-uploader {
        border: 2px dashed #3498db;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        background-color: #f8f9fa;
        margin: 1rem 0;
    }
    
    .query-input {
        background-color: #f8f9fa;
        border: 2px solid #e9ecef;
        border-radius: 10px;
        padding: 1rem;
        font-size: 1.1rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'researcher' not in st.session_state:
    st.session_state.researcher = None
if 'research_history' not in st.session_state:
    st.session_state.research_history = []
if 'documents_loaded' not in st.session_state:
    st.session_state.documents_loaded = False

def generate_topic_keywords(query: str, result: Dict[str, Any]) -> str:
    """Generate topic-specific keywords for filename"""
    # Extract key terms from query
    query_words = re.findall(r'\b[A-Za-z]{3,}\b', query.lower())
    
    # Remove common stop words
    stop_words = {'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'what', 'how', 'why', 'when', 'where', 'who', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'can', 'must', 'shall'}
    
    # Filter out stop words and get meaningful terms
    meaningful_words = [word for word in query_words if word not in stop_words and len(word) > 3]
    
    # Take first 3-4 meaningful words
    topic_words = meaningful_words[:4]
    
    # If we have topic words, use them
    if topic_words:
        topic_keywords = '_'.join(topic_words)
    else:
        # Fallback to generic terms
        topic_keywords = 'research'
    
    # Add timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    return f"{topic_keywords}_report_{timestamp}"

def create_export_filename(query: str, result: Dict[str, Any], format: str) -> str:
    """Create a descriptive filename for export"""
    base_name = generate_topic_keywords(query, result)
    return f"{base_name}.{format}"

def initialize_researcher():
    """Initialize the Deep Researcher Agent"""
    try:
        with st.spinner("Initializing Deep Researcher Agent..."):
            researcher = AdvancedDeepResearcher()
            st.session_state.researcher = researcher
            st.session_state.documents_loaded = True
        return True
    except Exception as e:
        st.error(f"Failed to initialize researcher: {str(e)}")
        return False

def display_metrics():
    """Display system metrics"""
    if st.session_state.researcher:
        try:
            summary = st.session_state.researcher.get_research_summary()
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    label="Total Queries",
                    value=summary.get('total_queries', 0),
                    delta=None
                )
            
            with col2:
                st.metric(
                    label="Documents Indexed",
                    value=summary.get('total_documents', 0),
                    delta=None
                )
            
            with col3:
                avg_conf = summary.get('average_confidence', 0)
                st.metric(
                    label="Avg Confidence",
                    value=f"{avg_conf:.2f}",
                    delta=None
                )
            
            with col4:
                st.metric(
                    label="Recent Queries",
                    value=len(summary.get('recent_queries', [])),
                    delta=None
                )
        except Exception as e:
            st.warning(f"Could not load metrics: {str(e)}")

def display_research_result(result):
    """Display research result in a clean format"""
    with st.container():
        st.markdown('<div class="research-result">', unsafe_allow_html=True)
        
        # Query
        st.markdown(f"**Query:** {result['query']}")
        
        # Analysis (main content)
        st.markdown("**Analysis:**")
        analysis_content = result.get('analysis', 'No analysis available')
        
        if isinstance(analysis_content, str):
            # Clean up the analysis text
            cleaned_analysis = analysis_content.strip()
            # Replace any weird concatenations
            import re
            cleaned_analysis = re.sub(r'([a-z])([A-Z])', r'\1. \2', cleaned_analysis)
            cleaned_analysis = re.sub(r'\s+', ' ', cleaned_analysis)
            st.write(cleaned_analysis)
        elif isinstance(analysis_content, dict):
            if 'summary' in analysis_content:
                summary = analysis_content['summary']
                # Clean up the summary text
                import re
                cleaned_summary = re.sub(r'([a-z])([A-Z])', r'\1. \2', summary)
                cleaned_summary = re.sub(r'\s+', ' ', cleaned_summary)
                st.write(cleaned_summary)
            else:
                st.write(str(analysis_content))
        else:
            st.write(str(analysis_content))
        
        # Findings count
        findings_count = len(result.get('findings', []))
        st.markdown(f"**Relevant Documents Found:** {findings_count}")
        
        # Show findings if available
        if result.get('findings'):
            st.markdown("**Key Findings:**")
            for i, finding in enumerate(result['findings'][:3], 1):
                if isinstance(finding, dict):
                    text = finding.get('text', str(finding))
                    source = finding.get('source', 'Unknown source')
                    
                    # Clean up the text for better display
                    cleaned_text = text.strip()
                    
                    # Clean up concatenation issues
                    import re
                    cleaned_text = re.sub(r'([a-z])([A-Z])', r'\1. \2', cleaned_text)
                    cleaned_text = re.sub(r'\s+', ' ', cleaned_text)
                    cleaned_text = re.sub(r'\.\s*\.', '.', cleaned_text)
                    
                    if len(cleaned_text) > 200:
                        # Try to find a good break point
                        last_period = cleaned_text[:200].rfind('.')
                        last_exclamation = cleaned_text[:200].rfind('!')
                        last_question = cleaned_text[:200].rfind('?')
                        
                        last_sentence_end = max(last_period, last_exclamation, last_question)
                        if last_sentence_end > 50:  # Only if we have a reasonable amount of text
                            cleaned_text = cleaned_text[:last_sentence_end + 1] + "..."
                        else:
                            cleaned_text = cleaned_text[:200] + "..."
                    
                    st.markdown(f"{i}. {cleaned_text}")
                    st.caption(f"Source: {source}")
                else:
                    st.markdown(f"{i}. {str(finding)[:200]}...")
        
        # Follow-up questions
        if result.get('follow_up_questions'):
            st.markdown("**💡 Suggested Follow-up Questions:**")
            st.markdown("Click on any question below to explore deeper:")
            
            # Create clickable buttons for follow-up questions
            for i, question in enumerate(result['follow_up_questions'][:4], 1):
                if st.button(f"❓ {question}", key=f"followup_{i}", use_container_width=True):
                    # Set the question as current query
                    st.session_state.current_query = question
                    st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)

def main():
    """Main application function"""
    
    # Header
    st.markdown('<h1 class="main-header">🔍 Deep Researcher Agent</h1>', unsafe_allow_html=True)
    st.markdown("**A sophisticated AI-powered research agent for intelligent document analysis and research**")
    
    # Sidebar
    with st.sidebar:
        # Header with logo and title
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0; border-bottom: 2px solid #e0e0e0; margin-bottom: 1.5rem;">
            <h2 style="margin: 0; color: #2c3e50; font-size: 1.5rem;">🔍 Deep Researcher</h2>
            <p style="margin: 0.5rem 0 0 0; color: #7f8c8d; font-size: 0.9rem;">AI-Powered Document Analysis</p>
        </div>
        """, unsafe_allow_html=True)
        
        # System Status
        st.markdown("### 🚀 System Status")
        if st.session_state.researcher:
            st.success("✅ Researcher Active")
            
            # Document count
            doc_count = len(st.session_state.researcher.vector_store.documents)
            if doc_count > 0:
                st.info(f"📊 {doc_count} documents loaded")
            else:
                st.warning("📄 No documents loaded")
        else:
            st.error("❌ Researcher Not Initialized")
            if st.button("🚀 Initialize Researcher", type="primary", use_container_width=True):
                if initialize_researcher():
                    st.success("Researcher initialized successfully!")
                    st.rerun()
                else:
                    st.error("Failed to initialize researcher")
        
        st.markdown("---")
        
        # Document Management Section
        st.markdown("### 📄 Document Management")
        
        # File uploader with better styling
        uploaded_files = st.file_uploader(
            "Choose files to analyze",
            type=['pdf', 'docx', 'txt', 'html', 'md'],
            accept_multiple_files=True,
            help="Upload documents for research and analysis",
            label_visibility="collapsed"
        )
        
        if uploaded_files and st.session_state.researcher:
            # Show uploaded files
            st.markdown(f"**📁 {len(uploaded_files)} file(s) selected:**")
            for file in uploaded_files:
                st.caption(f"• {file.name}")
            
            # Upload options
            st.markdown("**⚙️ Upload Options:**")
            clear_existing = st.checkbox(
                "Clear existing documents", 
                value=True, 
                help="Uncheck to add to existing documents"
            )
            
            # Action buttons
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("📤 Process Documents", type="primary", use_container_width=True):
                    try:
                        with st.spinner("Processing documents..."):
                            temp_files = []
                            
                            # Save uploaded files to temporary locations
                            for uploaded_file in uploaded_files:
                                try:
                                    # Get file extension
                                    file_extension = uploaded_file.name.split('.')[-1]
                                    
                                    # Create temporary file
                                    temp_file = tempfile.NamedTemporaryFile(
                                        delete=False, 
                                        suffix=f".{file_extension}",
                                        prefix="upload_"
                                    )
                                    
                                    # Write file content
                                    temp_file.write(uploaded_file.getvalue())
                                    temp_file.close()
                                    temp_files.append(temp_file.name)
                                    
                                    st.info(f"📄 Saved: {uploaded_file.name} → {temp_file.name}")
                                    
                                except Exception as e:
                                    st.error(f"❌ Failed to save {uploaded_file.name}: {str(e)}")
                                    continue
                            
                            if not temp_files:
                                st.error("❌ No files were successfully saved for processing")
                                return
                            
                            # Clear existing documents if requested
                            if clear_existing:
                                st.info("🧹 Clearing existing documents...")
                                clear_result = st.session_state.researcher.clear_documents()
                                if clear_result:
                                    st.success("✅ Existing documents cleared")
                                else:
                                    st.warning("⚠️ Warning: Could not clear existing documents")
                            else:
                                st.info("📄 Adding to existing documents...")
                            
                            # Process documents
                            st.info("🔄 Processing documents...")
                            results = st.session_state.researcher.add_documents(temp_files)
                            
                            # Clean up temporary files
                            for temp_file in temp_files:
                                try:
                                    os.unlink(temp_file)
                                except Exception as e:
                                    st.warning(f"⚠️ Could not delete temporary file {temp_file}: {e}")
                            
                            # Show results
                            if results['processed'] > 0:
                                st.success(f"✅ Successfully processed {results['processed']} documents!")
                                st.session_state.documents_loaded = True
                                
                                # Show document count
                                doc_count = len(st.session_state.researcher.vector_store.documents)
                                st.info(f"📊 Total documents in database: {doc_count}")
                            else:
                                st.error("❌ No documents were processed successfully")
                            
                            if results['failed'] > 0:
                                st.warning(f"⚠️ Failed to process {results['failed']} documents")
                                if results.get('errors'):
                                    for error in results['errors']:
                                        st.error(f"   • {error}")
                    
                    except Exception as e:
                        st.error(f"❌ Upload failed: {str(e)}")
                        st.error("Please check the file format and try again")
            
            with col2:
                if st.button("🗑️ Clear All", type="secondary", use_container_width=True):
                    clear_result = st.session_state.researcher.clear_documents()
                    st.session_state.documents_loaded = False
                    if clear_result:
                        st.success("All documents cleared!")
                        st.rerun()
                    else:
                        st.error("Failed to clear documents")
        
        # Quick Actions Section
        if st.session_state.researcher:
            st.markdown("---")
            st.markdown("### ⚡ Quick Actions")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("🧪 Test Sample", type="secondary", use_container_width=True, help="Load sample document for testing"):
                    try:
                        # Create a sample document
                        sample_content = """
                        This is a sample document about artificial intelligence.
                        AI is a branch of computer science that aims to create intelligent machines.
                        Machine learning is a subset of AI that focuses on algorithms.
                        Deep learning uses neural networks with multiple layers.
                        """
                        
                        # Clear existing documents
                        st.session_state.researcher.clear_documents()
                        
                        # Save sample document
                        sample_file = tempfile.NamedTemporaryFile(delete=False, suffix=".txt", prefix="sample_")
                        sample_file.write(sample_content.encode('utf-8'))
                        sample_file.close()
                        
                        # Process sample document
                        results = st.session_state.researcher.add_documents([sample_file.name])
                        
                        # Clean up
                        os.unlink(sample_file.name)
                        
                        if results['processed'] > 0:
                            st.success("✅ Sample document processed successfully!")
                            st.session_state.documents_loaded = True
                        else:
                            st.error("❌ Failed to process sample document")
                            
                    except Exception as e:
                        st.error(f"❌ Test failed: {str(e)}")
            
            with col2:
                if st.button("📊 Status", type="secondary", use_container_width=True, help="Check system status"):
                    doc_count = len(st.session_state.researcher.vector_store.documents)
                    st.info(f"📊 Documents in database: {doc_count}")
                    
                    if doc_count > 0:
                        st.success("✅ System is working correctly")
                    else:
                        st.warning("⚠️ No documents loaded")
        
        # Export Section
        if 'current_result' in st.session_state:
            st.markdown("---")
            st.markdown("### 📄 Export Results")
            
            # Export buttons with better styling
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("📄 PDF", help="Download as PDF", use_container_width=True):
                    try:
                        filename = create_export_filename(
                            st.session_state.current_result['query'], 
                            st.session_state.current_result, 
                            "pdf"
                        )
                        path = st.session_state.researcher.export_research(
                            st.session_state.current_result, "pdf", filename
                        )
                        
                        with open(path, 'rb') as file:
                            file_content = file.read()
                        
                        st.download_button(
                            label="📥 Download PDF",
                            data=file_content,
                            file_name=filename,
                            mime="application/pdf",
                            type="primary",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"PDF export failed: {str(e)}")
            
            with col2:
                if st.button("📝 MD", help="Download as Markdown", use_container_width=True):
                    try:
                        filename = create_export_filename(
                            st.session_state.current_result['query'], 
                            st.session_state.current_result, 
                            "md"
                        )
                        path = st.session_state.researcher.export_research(
                            st.session_state.current_result, "markdown", filename
                        )
                        
                        with open(path, 'r', encoding='utf-8') as file:
                            file_content = file.read()
                        
                        st.download_button(
                            label="📥 Download MD",
                            data=file_content,
                            file_name=filename,
                            mime="text/markdown",
                            type="primary",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"Markdown export failed: {str(e)}")
        
        # Research History Section
        if st.session_state.research_history:
            st.markdown("---")
            st.markdown("### 📚 Recent Research")
            for i, query in enumerate(st.session_state.research_history[-5:], 1):
                if st.button(f"{i}. {query[:40]}...", key=f"history_{i}", use_container_width=True):
                    st.session_state.current_query = query
        
        # Footer
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0; color: #7f8c8d; font-size: 0.8rem;">
            <p style="margin: 0;">🔍 Deep Researcher Agent</p>
            <p style="margin: 0.25rem 0 0 0;">v2.0 - AI-Powered Research</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Main content area
    if not st.session_state.researcher:
        st.markdown("""
        <div class="info-message">
        <h3>Welcome to Deep Researcher Agent!</h3>
        <p>This powerful AI research tool can help you:</p>
        <ul>
            <li>📖 Analyze and search through documents</li>
            <li>🔍 Conduct intelligent research queries</li>
            <li>📊 Generate insights and summaries</li>
            <li>📄 Export research reports</li>
        </ul>
        <p><strong>Get started by clicking "Initialize Researcher" in the sidebar!</strong></p>
        </div>
        """, unsafe_allow_html=True)
        
        # Features showcase
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 🎯 Key Features")
            st.markdown("""
            - **Local Processing**: All analysis happens on your machine
            - **Multi-format Support**: PDF, DOCX, TXT, HTML, Markdown
            - **Smart Search**: Vector-based similarity search
            - **AI Summarization**: Intelligent content summarization
            - **Export Options**: PDF and Markdown reports
            """)
        
        with col2:
            st.markdown("### 🚀 Quick Actions")
            st.markdown("""
            1. Initialize the researcher
            2. Upload your documents
            3. Ask research questions
            4. Export your findings
            """)
        
        return
    
    # Display metrics
    display_metrics()
    
    # Research interface
    st.markdown('<h2 class="sub-header">🔍 Research Interface</h2>', unsafe_allow_html=True)
    
    # Query input
    query = st.text_area(
        "Enter your research query:",
        value=st.session_state.get('current_query', ''),
        height=100,
        help="Ask any question about your uploaded documents"
    )
    
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        max_results = st.slider("Max Results", 1, 20, 10)
    
    with col2:
        if st.button("🔍 Research", type="primary"):
            if query.strip():
                # Check if documents are loaded
                doc_count = len(st.session_state.researcher.vector_store.documents)
                if doc_count == 0:
                    st.warning("⚠️ No documents loaded! Please upload and process documents first.")
                    return
                
                with st.spinner("Conducting research..."):
                    try:
                        result = st.session_state.researcher.research(query, max_results=max_results)
                        st.session_state.research_history.append(query)
                        st.session_state.current_result = result
                    except Exception as e:
                        st.error(f"Research failed: {str(e)}")
            else:
                st.warning("Please enter a research query")
    
    with col3:
        if 'current_result' in st.session_state:
            st.markdown("**📊 Export Results**")
            export_format = st.selectbox("Export Format", ["Markdown", "PDF"], key="export_format")
            
            if export_format == "Markdown":
                filename = create_export_filename(
                    st.session_state.current_result['query'], 
                    st.session_state.current_result, 
                    "md"
                )
                try:
                    path = st.session_state.researcher.export_research(
                        st.session_state.current_result, "markdown", filename
                    )
                    
                    with open(path, 'r', encoding='utf-8') as file:
                        file_content = file.read()
                    
                    st.download_button(
                        label="📄 Download Markdown",
                        data=file_content,
                        file_name=filename,
                        mime="text/markdown",
                        type="primary"
                    )
                except Exception as e:
                    st.error(f"Markdown export failed: {str(e)}")
            
            else:  # PDF
                filename = create_export_filename(
                    st.session_state.current_result['query'], 
                    st.session_state.current_result, 
                    "pdf"
                )
                try:
                    path = st.session_state.researcher.export_research(
                        st.session_state.current_result, "pdf", filename
                    )
                    
                    with open(path, 'rb') as file:
                        file_content = file.read()
                    
                    st.download_button(
                        label="📄 Download PDF",
                        data=file_content,
                        file_name=filename,
                        mime="application/pdf",
                        type="primary"
                    )
                except Exception as e:
                    st.error(f"PDF export failed: {str(e)}")
        else:
            st.info("Conduct research first to enable export")
    
    # Display results
    if 'current_result' in st.session_state:
        st.markdown('<h2 class="sub-header">📋 Research Results</h2>', unsafe_allow_html=True)
        display_research_result(st.session_state.current_result)
    
    # Research history visualization
    if st.session_state.research_history:
        st.markdown('<h2 class="sub-header">📈 Research Analytics</h2>', unsafe_allow_html=True)
        
        # Create a simple chart of research activity
        history_df = pd.DataFrame({
            'Query': st.session_state.research_history,
            'Timestamp': [datetime.now()] * len(st.session_state.research_history)
        })
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Research Activity**")
            st.bar_chart(history_df['Query'].value_counts())
        
        with col2:
            st.markdown("**Query Length Distribution**")
            query_lengths = [len(q) for q in st.session_state.research_history]
            st.bar_chart(pd.DataFrame({'Length': query_lengths}))
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; margin-top: 2rem;">
        <p>Deep Researcher Agent - Powered by AI | Built with Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    # Create necessary directories
    create_directories()
    
    # Run the app
    main()
