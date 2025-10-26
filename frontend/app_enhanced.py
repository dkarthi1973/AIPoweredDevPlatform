"""
Enhanced Streamlit Frontend with Real-Time Progress Tracking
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
API_URL = "http://localhost:8000"
API_BASE_URL = f"{API_URL}/api"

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
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    .agent-box {
        padding: 1rem;
        border-radius: 8px;
        background: #f0f2f6;
        border-left: 4px solid #667eea;
        margin: 0.5rem 0;
    }
    .log-entry {
        font-family: 'Courier New', monospace;
        font-size: 0.9rem;
        padding: 0.3rem;
        border-bottom: 1px solid #e0e0e0;
    }
</style>
""", unsafe_allow_html=True)


def check_api_health() -> bool:
    """Check if API is available"""
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        return response.status_code == 200
    except requests.exceptions.ConnectionError:
        return False
    except requests.exceptions.Timeout:
        return False
    except Exception as e:
        print(f"Health check error: {e}")
        return False


def show_realtime_progress(project_id: int):
    """Show real-time progress updates for project generation"""
    st.markdown("---")
    st.subheader("📊 Real-Time Generation Progress")
    
    # Create placeholders
    col1, col2 = st.columns([2, 1])
    
    with col1:
        progress_bar = st.progress(0, text="Initializing...")
        status_container = st.empty()
        
    with col2:
        agent_container = st.empty()
        steps_container = st.empty()
    
    logs_expander = st.expander("📋 Detailed Activity Log", expanded=True)
    
    # Poll for progress updates
    max_attempts = 180  # 3 minutes max (2 sec intervals)
    attempt = 0
    last_percentage = 0
    
    while attempt < max_attempts:
        try:
            response = requests.get(
                f"{API_BASE_URL}/projects/{project_id}/progress/current",
                timeout=5
            )
            
            if response.status_code == 200:
                progress = response.json()
                
                # Update progress bar
                percentage = progress.get("progress_percentage", 0)
                current_step = progress.get("current_step", "Processing...")
                progress_bar.progress(percentage / 100, text=f"{percentage}% - {current_step}")
                
                # Update status
                status = progress.get("status", "unknown")
                agent = progress.get("current_agent", "")
                
                # Status display
                status_emoji = {
                    "generating": "🔄",
                    "completed": "✅",
                    "failed": "❌",
                    "pending": "⏳"
                }.get(status, "🤖")
                
                with status_container:
                    st.markdown(f"### {status_emoji} Status: **{status.upper()}**")
                    if agent and agent != "initializing":
                        st.markdown(f"**Current Step:** {current_step}")
                
                # Agent display
                if agent and agent != "initializing":
                    agent_emoji = {
                        "Planner": "🎯",
                        "Coder": "💻",
                        "Reviewer": "🔍"
                    }.get(agent, "🤖")
                    
                    with agent_container:
                        st.markdown(f"""
                        <div class="agent-box">
                            <h3>{agent_emoji} {agent} Agent</h3>
                            <p>Working on your project...</p>
                        </div>
                        """, unsafe_allow_html=True)
                
                # Steps completed
                steps = progress.get("steps_completed", [])
                if steps:
                    with steps_container:
                        st.markdown("**✓ Completed Steps:**")
                        for step in steps:
                            st.markdown(f"✅ {step}")
                
                # Show logs
                logs = progress.get("logs", [])
                if logs:
                    with logs_expander:
                        # Show all logs in reverse order (newest first)
                        for log in reversed(logs):
                            timestamp = log.get("timestamp", "")
                            message = log.get("message", "")
                            if timestamp:
                                time_str = datetime.fromisoformat(timestamp).strftime("%H:%M:%S")
                                st.markdown(f"<div class='log-entry'>[{time_str}] {message}</div>", 
                                          unsafe_allow_html=True)
                            else:
                                st.markdown(f"<div class='log-entry'>{message}</div>", 
                                          unsafe_allow_html=True)
                
                # Check if completed or failed
                if status in ["completed", "failed"]:
                    if status == "completed":
                        st.success("🎉 Project generated successfully!")
                        st.balloons()
                    else:
                        st.error("❌ Project generation failed. Check the logs above for details.")
                    break
                
                # Only increment if we got a valid response
                if percentage > last_percentage:
                    last_percentage = percentage
                    attempt = 0  # Reset timeout if we're making progress
            
            time.sleep(2)  # Poll every 2 seconds
            attempt += 1
            
        except Exception as e:
            st.warning(f"⚠️ Connection error: {str(e)}")
            time.sleep(3)
            attempt += 1
    
    if attempt >= max_attempts:
        st.warning("⏱️ Progress tracking timed out. Check project status in the project list.")
    
    st.markdown("---")
    if st.button("🔄 Refresh Page"):
        st.rerun()


def main():
    """Main application"""
    
    # Header
    st.markdown('<h1 class="main-header">🚀 AI Development Platform</h1>', unsafe_allow_html=True)
    st.markdown("Transform your ideas into code with AI-powered agents")
    
    # Check API health
    if not check_api_health():
        st.error("⚠️ Cannot connect to backend API. Please ensure the backend is running on http://localhost:8000")
        
        # Debug information
        with st.expander("🔍 Troubleshooting"):
            st.markdown("""
            **Backend not responding. Please check:**
            
            1. **Is the backend running?**
               ```bash
               python run_backend.py
               ```
            
            2. **Test the backend directly:**
               - Open: http://localhost:8000/health
               - Should see: `{"status": "healthy", ...}`
            
            3. **Check backend logs:**
               - Look for errors in the terminal running backend
               - Should show: "Uvicorn running on http://0.0.0.0:8000"
            
            4. **Port conflict?**
               - Make sure port 8000 is not in use
               - Try: `netstat -ano | findstr :8000` (Windows)
               - Or: `lsof -i :8000` (Mac/Linux)
            
            5. **Restart everything:**
               ```bash
               # Stop backend (Ctrl+C)
               # Then restart:
               python run_backend.py
               ```
            
            **Current Configuration:**
            - API URL: `http://localhost:8000`
            - Health Check: `http://localhost:8000/health`
            """)
            
            # Test button
            if st.button("🔄 Test Connection Again"):
                if check_api_health():
                    st.success("✅ Connected! Refresh the page.")
                    st.rerun()
                else:
                    st.error("❌ Still cannot connect. Check the steps above.")
        
        return
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to", [
        "🏠 Home",
        "✨ Create Project",
        "📁 My Projects",
        "💬 Chat",
        "ℹ️ Help"
    ])
    
    if page == "🏠 Home":
        show_home()
    elif page == "✨ Create Project":
        show_create_project()
    elif page == "📁 My Projects":
        show_projects()
    elif page == "💬 Chat":
        show_chat()
    elif page == "ℹ️ Help":
        show_help()


def show_home():
    """Show home page"""
    st.header("Welcome to AI Development Platform")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("⚡ Speed", "Minutes vs Days")
    with col2:
        st.metric("🎯 Accuracy", "Best Practices")
    with col3:
        st.metric("🔒 Privacy", "100% Local")
    
    st.markdown("---")
    
    st.subheader("🚀 Features")
    features = """
    - **Natural Language to Code**: Describe what you want, get working code
    - **Multi-Agent System**: Planner, Coder, and Reviewer agents work together
    - **Real-Time Progress**: Watch your project being built live
    - **Full-Stack Generation**: Backend, frontend, database, and documentation
    - **Local LLM Processing**: Your data stays on your machine
    - **Multiple Tech Stacks**: Python, JavaScript, and more
    """
    st.markdown(features)
    
    st.markdown("---")
    st.info("👉 Click **'✨ Create Project'** in the sidebar to get started!")


def show_create_project():
    """Show project creation page"""
    st.header("✨ Create New Project")
    
    with st.form("create_project_form"):
        name = st.text_input("Project Name *", placeholder="e.g., Task Manager API")
        
        description = st.text_area(
            "Description (Optional)",
            placeholder="Brief description of your project"
        )
        
        user_prompt = st.text_area(
            "What do you want to build? *",
            placeholder="""Describe your project in detail. For example:

Create a REST API for a task management system with:
- User authentication (JWT)
- CRUD operations for tasks
- Task categories
- Filtering by status (pending, in-progress, completed)
- Due date tracking
- Priority levels""",
            height=200
        )
        
        tech_stack = st.multiselect(
            "Preferred Tech Stack (Optional)",
            ["Python", "FastAPI", "Flask", "Django", "JavaScript", "Node.js",
             "Express", "React", "Vue", "Angular", "PostgreSQL", "MongoDB", "SQLite", "MySQL"],
            help="Select technologies you'd like to use"
        )
        
        col1, col2 = st.columns([1, 3])
        with col1:
            submit = st.form_submit_button("🚀 Generate Project", use_container_width=True)
        with col2:
            st.caption("⏱️ Generation typically takes 1-3 minutes")
        
        if submit:
            if not name or not user_prompt:
                st.error("❌ Please provide both project name and description")
                return
            
            if len(user_prompt) < 20:
                st.error("❌ Please provide a more detailed description (at least 20 characters)")
                return
            
            with st.spinner("Creating project..."):
                try:
                    response = requests.post(
                        f"{API_BASE_URL}/projects",
                        json={
                            "name": name,
                            "description": description or None,
                            "user_prompt": user_prompt,
                            "tech_stack": tech_stack if tech_stack else None
                        },
                        timeout=10
                    )
                    
                    if response.status_code == 201:
                        project = response.json()
                        st.success(f"✅ Project '{name}' created! (ID: {project['id']})")
                        st.info("🤖 AI agents are now generating your project...")
                        
                        # Show real-time progress
                        show_realtime_progress(project["id"])
                        
                    else:
                        st.error(f"❌ Error: {response.text}")
                except Exception as e:
                    st.error(f"❌ Error creating project: {str(e)}")


def show_projects():
    """Show projects list"""
    st.header("📁 My Projects")
    
    try:
        response = requests.get(f"{API_BASE_URL}/projects?limit=50", timeout=10)
        
        if response.status_code == 200:
            projects = response.json()
            
            if not projects:
                st.info("No projects yet. Create your first project!")
                return
            
            # Filter options
            col1, col2 = st.columns([2, 1])
            with col1:
                search = st.text_input("🔍 Search projects", "")
            with col2:
                status_filter = st.selectbox("Filter by status", 
                                            ["All", "completed", "generating", "pending", "failed"])
            
            # Filter projects
            filtered = projects
            if search:
                filtered = [p for p in filtered if search.lower() in p.get("name", "").lower()]
            if status_filter != "All":
                filtered = [p for p in filtered if p.get("status") == status_filter]
            
            st.markdown(f"**Showing {len(filtered)} of {len(projects)} projects**")
            
            # Display projects
            for project in filtered:
                show_project_card(project)
                
        else:
            st.error(f"Failed to load projects: {response.status_code}")
    
    except Exception as e:
        st.error(f"Error loading projects: {e}")


def show_project_card(project: Dict):
    """Display a single project card"""
    with st.container():
        col1, col2, col3 = st.columns([3, 1, 1])
        
        with col1:
            st.subheader(project.get("name", "Unnamed Project"))
            if project.get("description"):
                st.caption(project["description"])
        
        with col2:
            status = project.get("status", "unknown")
            status_colors = {
                "completed": "🟢",
                "generating": "🟡",
                "pending": "⚪",
                "failed": "🔴"
            }
            st.markdown(f"{status_colors.get(status, '⚫')} **{status.upper()}**")
        
        with col3:
            if st.button("View Details", key=f"view_{project['id']}"):
                st.session_state.selected_project = project['id']
                show_project_details(project['id'])
        
        st.markdown("---")


def show_project_details(project_id: int):
    """Show detailed project view"""
    st.subheader(f"Project Details - ID: {project_id}")
    
    try:
        # Get files
        response = requests.get(f"{API_BASE_URL}/projects/{project_id}/files", timeout=10)
        
        if response.status_code == 200:
            files = response.json()
            
            if not files:
                st.warning("No files generated yet")
                return
            
            st.success(f"✅ {len(files)} files generated")
            
            # File viewer
            for file in files:
                with st.expander(f"📄 {file['path']}" + (" ⭐ Main" if file.get('is_main') else "")):
                    st.code(file['content'], language=file.get('type', 'text'))
        
    except Exception as e:
        st.error(f"Error loading files: {e}")


def show_chat():
    """Show chat interface"""
    st.header("💬 Chat with AI")
    st.info("Chat feature coming soon!")


def show_help():
    """Show help page"""
    st.header("ℹ️ Help & Documentation")
    
    st.markdown("""
    ## Quick Start Guide
    
    ### 1. Create a Project
    - Navigate to **'✨ Create Project'**
    - Enter a project name
    - Describe what you want to build in detail
    - Click **'🚀 Generate Project'**
    - Watch the real-time progress as AI agents build your project
    
    ### 2. Progress Tracking
    The platform uses three AI agents:
    - **🎯 Planner Agent**: Analyzes requirements and designs architecture
    - **💻 Coder Agent**: Generates code files
    - **🔍 Reviewer Agent**: Reviews code quality
    
    ### 3. View Generated Projects
    - Go to **'📁 My Projects'**
    - Browse your projects
    - Click **'View Details'** to see generated files
    - Download and use the code
    
    ## Tips for Better Results
    
    ✅ **Be Specific**: The more detail you provide, the better the results
    
    ✅ **Include Requirements**: List all features you want
    
    ✅ **Specify Tech Stack**: Mention preferred technologies
    
    ✅ **Provide Context**: Explain the use case
    
    ## Example Prompts
    
    **Good Prompt:**
    ```
    Create a REST API for a blog platform with:
    - User authentication using JWT
    - Post creation, editing, and deletion
    - Comments on posts
    - Like/unlike functionality
    - User profiles with avatars
    - Search posts by title or content
    - Pagination for post lists
    Use FastAPI and PostgreSQL
    ```
    
    **Bad Prompt:**
    ```
    Make a blog
    ```
    
    ## Troubleshooting
    
    **Project taking too long?**
    - Generation typically takes 1-3 minutes
    - Complex projects may take longer
    - Watch the progress bar for status
    
    **Generation failed?**
    - Check if Ollama is running: `ollama serve`
    - Verify models are installed: `ollama list`
    - Check backend logs for errors
    
    **Can't see progress?**
    - Refresh the page
    - Check API connection
    - Ensure backend is running
    
    ## System Requirements
    
    - Python 3.8+
    - Ollama installed
    - Models: Llama 3.1, Mistral
    - 8GB+ RAM recommended
    
    ## Need More Help?
    
    📖 Check the documentation files:
    - USE_CASES_AND_ARCHITECTURE.txt
    - QUICK_REFERENCE.txt
    - ARCHITECTURE.md
    - Troubleshooting guides
    
    🐛 Having issues? Check the backend logs for detailed error messages.
    """)


if __name__ == "__main__":
    main()
