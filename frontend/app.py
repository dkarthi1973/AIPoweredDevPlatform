"""
Streamlit Frontend for AI Development Platform
"""
import sys
import os
from pathlib import Path

# Add parent directory to path for imports
frontend_dir = Path(__file__).resolve().parent
project_root = frontend_dir.parent
sys.path.insert(0, str(project_root))

import streamlit as st
import requests
import json
from datetime import datetime
from typing import Dict, List, Optional
import time

# Configuration
API_BASE_URL = "http://localhost:8000/api"

# Page configuration
st.set_page_config(
    page_title="AI Development Platform",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .project-card {
        padding: 1.5rem;
        border-radius: 10px;
        background: #f8f9fa;
        border-left: 4px solid #667eea;
        margin-bottom: 1rem;
    }
    .status-badge {
        padding: 0.25rem 0.75rem;
        border-radius: 12px;
        font-size: 0.85rem;
        font-weight: bold;
    }
    .status-completed { background: #28a745; color: white; }
    .status-generating { background: #ffc107; color: black; }
    .status-pending { background: #6c757d; color: white; }
    .status-failed { background: #dc3545; color: white; }
    .code-block {
        background: #1e1e1e;
        padding: 1rem;
        border-radius: 5px;
        color: #d4d4d4;
        font-family: 'Courier New', monospace;
        overflow-x: auto;
    }
</style>
""", unsafe_allow_html=True)


def check_api_health() -> bool:
    """Check if API is available"""
    try:
        response = requests.get(f"{API_BASE_URL.replace('/api', '')}/health", timeout=2)
        return response.status_code == 200
    except:
        return False


def create_project(name: str, description: str, prompt: str, tech_stack: List[str]) -> Optional[Dict]:
    """Create a new project"""
    try:
        payload = {
            "name": name,
            "description": description,
            "user_prompt": prompt,
            "tech_stack": tech_stack
        }
        response = requests.post(f"{API_BASE_URL}/projects", json=payload)
        if response.status_code == 201:
            return response.json()
        return None
    except Exception as e:
        st.error(f"Error creating project: {e}")
        return None


def get_projects() -> List[Dict]:
    """Get all projects"""
    try:
        response = requests.get(f"{API_BASE_URL}/projects?limit=50")
        if response.status_code == 200:
            data = response.json()
            return data.get("projects", [])
        return []
    except Exception as e:
        st.error(f"Error fetching projects: {e}")
        return []


def get_project_details(project_id: int) -> Optional[Dict]:
    """Get project details"""
    try:
        response = requests.get(f"{API_BASE_URL}/projects/{project_id}")
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        st.error(f"Error fetching project: {e}")
        return None


def get_project_files(project_id: int) -> List[Dict]:
    """Get project files"""
    try:
        response = requests.get(f"{API_BASE_URL}/projects/{project_id}/files")
        if response.status_code == 200:
            return response.json()
        return []
    except Exception as e:
        st.error(f"Error fetching files: {e}")
        return []


def send_chat_message(message: str, project_id: Optional[int] = None) -> Optional[str]:
    """Send chat message"""
    try:
        payload = {"message": message}
        if project_id:
            payload["project_id"] = project_id
        
        response = requests.post(f"{API_BASE_URL}/chat", json=payload)
        if response.status_code == 200:
            return response.json().get("message")
        return None
    except Exception as e:
        st.error(f"Error sending message: {e}")
        return None


def generate_code(prompt: str, file_type: str) -> Optional[Dict]:
    """Generate code"""
    try:
        payload = {
            "prompt": prompt,
            "file_type": file_type
        }
        response = requests.post(f"{API_BASE_URL}/generate-code", json=payload)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        st.error(f"Error generating code: {e}")
        return None


def render_status_badge(status: str) -> str:
    """Render status badge HTML"""
    return f'<span class="status-badge status-{status}">{status.upper()}</span>'


# Initialize session state
if 'current_project' not in st.session_state:
    st.session_state.current_project = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'page' not in st.session_state:
    st.session_state.page = 'home'


# Sidebar
with st.sidebar:
    st.markdown("### 🚀 AI Dev Platform")
    st.markdown("---")
    
    # Check API health
    if check_api_health():
        st.success("✅ API Connected")
    else:
        st.error("❌ API Disconnected")
        st.info("Start the API server:\n```bash\npython backend/main.py\n```")
    
    st.markdown("---")
    
    # Navigation
    st.markdown("### Navigation")
    if st.button("🏠 Home", use_container_width=True):
        st.session_state.page = 'home'
        st.rerun()
    
    if st.button("📁 Projects", use_container_width=True):
        st.session_state.page = 'projects'
        st.rerun()
    
    if st.button("💬 Chat Assistant", use_container_width=True):
        st.session_state.page = 'chat'
        st.rerun()
    
    if st.button("⚡ Quick Generate", use_container_width=True):
        st.session_state.page = 'generate'
        st.rerun()
    
    st.markdown("---")
    st.markdown("### About")
    st.info("""
    **AI Development Platform**
    
    Build production-ready applications using natural language.
    
    Powered by:
    - 🦙 Llama 3.1
    - 🌟 Mistral
    - 🔗 LangGraph
    - ⚡ FastAPI
    """)


# Main content
if st.session_state.page == 'home':
    # Home page
    st.markdown('<h1 class="main-header">🚀 AI Development Platform</h1>', unsafe_allow_html=True)
    st.markdown("### Build Full-Stack Applications with Natural Language")
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 🎯 Plan")
        st.write("AI analyzes your requirements and creates a detailed project plan")
    
    with col2:
        st.markdown("### 💻 Code")
        st.write("Generate production-ready code with best practices and documentation")
    
    with col3:
        st.markdown("### 🔍 Review")
        st.write("Automated code review with suggestions for improvements")
    
    st.markdown("---")
    
    # Quick start
    st.markdown("## 🎬 Quick Start")
    
    with st.form("quick_create"):
        project_name = st.text_input("Project Name", placeholder="My Awesome App")
        project_desc = st.text_area(
            "Describe Your Application",
            placeholder="Create a REST API for a todo application with user authentication...",
            height=150
        )
        
        tech_options = st.multiselect(
            "Preferred Technologies (Optional)",
            ["Python", "FastAPI", "React", "Vue.js", "PostgreSQL", "MongoDB", "SQLite"],
            default=["Python", "FastAPI"]
        )
        
        submitted = st.form_submit_button("🚀 Create Project", use_container_width=True)
        
        if submitted and project_name and project_desc:
            with st.spinner("Creating your project..."):
                project = create_project(
                    name=project_name,
                    description=project_desc,
                    prompt=project_desc,
                    tech_stack=tech_options
                )
                
                if project:
                    st.success(f"✅ Project '{project_name}' created successfully!")
                    st.session_state.current_project = project['id']
                    time.sleep(1)
                    st.session_state.page = 'projects'
                    st.rerun()
                else:
                    st.error("Failed to create project. Please try again.")

elif st.session_state.page == 'projects':
    # Projects page
    st.markdown('<h1 class="main-header">📁 My Projects</h1>', unsafe_allow_html=True)
    
    projects = get_projects()
    
    if not projects:
        st.info("No projects yet. Create your first project!")
    else:
        # Filter
        col1, col2 = st.columns([3, 1])
        with col1:
            search = st.text_input("🔍 Search projects", placeholder="Search by name...")
        with col2:
            status_filter = st.selectbox("Status", ["All", "completed", "generating", "pending", "failed"])
        
        # Filter projects
        filtered_projects = projects
        if search:
            filtered_projects = [p for p in filtered_projects if search.lower() in p['name'].lower()]
        if status_filter != "All":
            filtered_projects = [p for p in filtered_projects if p['status'] == status_filter]
        
        # Display projects
        for project in filtered_projects:
            with st.container():
                st.markdown(f"""
                <div class="project-card">
                    <h3>{project['name']} {render_status_badge(project['status'])}</h3>
                    <p>{project.get('description', 'No description')}</p>
                    <small>Created: {project['created_at']}</small>
                </div>
                """, unsafe_allow_html=True)
                
                col1, col2, col3 = st.columns([1, 1, 4])
                with col1:
                    if st.button(f"View Details", key=f"view_{project['id']}"):
                        st.session_state.current_project = project['id']
                        st.rerun()
                
                with col2:
                    if st.button(f"View Files", key=f"files_{project['id']}"):
                        st.session_state.current_project = project['id']
                        with st.expander(f"Files for {project['name']}", expanded=True):
                            files = get_project_files(project['id'])
                            if files:
                                for file in files:
                                    st.markdown(f"**{file['path']}**")
                                    st.code(file['content'], language=file['type'])
                            else:
                                st.info("No files generated yet")
    
    # Show current project details
    if st.session_state.current_project:
        st.markdown("---")
        project_details = get_project_details(st.session_state.current_project)
        if project_details:
            st.markdown(f"### 📋 {project_details['name']}")
            st.write(project_details.get('description', ''))
            
            files = get_project_files(st.session_state.current_project)
            if files:
                st.markdown("#### Generated Files")
                for file in files:
                    with st.expander(f"📄 {file['path']}"):
                        st.code(file['content'], language=file['type'])

elif st.session_state.page == 'chat':
    # Chat page
    st.markdown('<h1 class="main-header">💬 AI Assistant</h1>', unsafe_allow_html=True)
    
    # Chat container
    chat_container = st.container()
    
    # Display chat history
    with chat_container:
        for msg in st.session_state.chat_history:
            with st.chat_message(msg['role']):
                st.write(msg['content'])
    
    # Chat input
    if prompt := st.chat_input("Ask me anything about software development..."):
        # Add user message
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.write(prompt)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = send_chat_message(prompt, st.session_state.current_project)
                if response:
                    st.write(response)
                    st.session_state.chat_history.append({"role": "assistant", "content": response})
                else:
                    st.error("Failed to get response")

elif st.session_state.page == 'generate':
    # Quick generate page
    st.markdown('<h1 class="main-header">⚡ Quick Code Generation</h1>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        code_prompt = st.text_area(
            "Describe the code you want to generate",
            placeholder="Create a Python function that validates email addresses using regex...",
            height=200
        )
    
    with col2:
        file_type = st.selectbox(
            "File Type",
            ["python", "javascript", "html", "css", "json"]
        )
    
    if st.button("✨ Generate Code", use_container_width=True):
        if code_prompt:
            with st.spinner("Generating code..."):
                result = generate_code(code_prompt, file_type)
                if result:
                    st.success("✅ Code generated successfully!")
                    st.markdown("### Generated Code")
                    st.code(result['code'], language=file_type)
                    
                    if result.get('explanation'):
                        with st.expander("💡 Explanation"):
                            st.write(result['explanation'])
                    
                    # Download button
                    st.download_button(
                        label="📥 Download Code",
                        data=result['code'],
                        file_name=f"generated.{file_type}",
                        mime="text/plain"
                    )
                else:
                    st.error("Failed to generate code")
        else:
            st.warning("Please enter a code description")


# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Built with ❤️ using FastAPI, Streamlit, LangGraph, and LLMs (Llama 3.1 & Mistral)</p>
</div>
""", unsafe_allow_html=True)
