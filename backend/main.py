"""
FastAPI Backend for AI Development Platform
"""
import sys
import os
from pathlib import Path

# Add parent directory to path for imports
backend_dir = Path(__file__).resolve().parent
project_root = backend_dir.parent
sys.path.insert(0, str(project_root))

from fastapi import FastAPI, HTTPException, Depends, status, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from sqlalchemy.orm import Session
from typing import List, Optional, Dict
from datetime import datetime
import json
import asyncio
import time
from collections import defaultdict

from database.connection import get_db, init_db, get_async_db
from database.models import Project, GeneratedFile, Conversation, AgentExecution
from models.schemas import (
    ProjectCreateRequest, ProjectResponse, ChatRequest, ChatResponse,
    CodeGenerationRequest, CodeGenerationResponse, HealthCheckResponse,
    ProjectListResponse, ErrorResponse, ProjectUpdateRequest
)
from models.llm import llm_manager
from agents.workflow import agent_workflow

from contextlib import asynccontextmanager

# Global progress tracking
project_progress: Dict[int, Dict] = defaultdict(lambda: {
    "status": "pending",
    "current_agent": None,
    "progress_percentage": 0,
    "current_step": "",
    "steps_completed": [],
    "total_steps": 5,
    "start_time": None,
    "logs": []
})

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler for startup and shutdown"""
    # Startup
    init_db()
    print("✅ AI Development Platform started successfully!")
    print("📊 Database initialized")
    print("🤖 LLM models ready")
    yield
    # Shutdown (if needed)
    print("👋 Shutting down...")


def update_progress(project_id: int, status: str = None, agent: str = None, 
                   step: str = None, percentage: int = None, log: str = None):
    """Update project progress for real-time tracking"""
    progress = project_progress[project_id]
    
    if status:
        progress["status"] = status
    if agent:
        progress["current_agent"] = agent
    if step:
        progress["current_step"] = step
        if step not in progress["steps_completed"]:
            progress["steps_completed"].append(step)
    if percentage is not None:
        progress["progress_percentage"] = percentage
    if log:
        progress["logs"].append({
            "timestamp": datetime.now().isoformat(),
            "message": log
        })
    
    # Auto-calculate percentage based on steps if not provided
    if percentage is None and progress["total_steps"] > 0:
        progress["progress_percentage"] = int(
            (len(progress["steps_completed"]) / progress["total_steps"]) * 100
        )
    
    project_progress[project_id] = progress

# Initialize FastAPI app with lifespan
app = FastAPI(
    title="AI Development Platform",
    description="Advanced AI-powered platform for building full-stack applications through natural language",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health", response_model=HealthCheckResponse)
async def health_check():
    """Check system health"""
    ollama_health = llm_manager.check_health()
    
    return HealthCheckResponse(
        status="healthy",
        timestamp=datetime.now(),  # Fixed: Using datetime.now() instead of utcnow()
        version="1.0.0",
        ollama_connected=any(v["available"] for v in ollama_health.values()),
        database_connected=True
    )


# Progress tracking endpoint (Server-Sent Events)
@app.get("/api/projects/{project_id}/progress")
async def get_project_progress_stream(project_id: int):
    """
    Stream real-time progress updates for a project
    Uses Server-Sent Events (SSE) for live updates
    """
    async def event_stream():
        """Generate SSE events"""
        # Send initial state
        if project_id in project_progress:
            data = json.dumps(project_progress[project_id])
            yield f"data: {data}\n\n"
        
        # Keep connection alive and send updates
        last_update = None
        timeout = 180  # 3 minutes timeout
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            if project_id in project_progress:
                current = project_progress[project_id]
                
                # Send update if changed
                if current != last_update:
                    data = json.dumps(current)
                    yield f"data: {data}\n\n"
                    last_update = current.copy()
                
                # Stop if completed or failed
                if current["status"] in ["completed", "failed"]:
                    break
            
            await asyncio.sleep(1)  # Check every second
        
        # Send final message
        yield f"data: {json.dumps({'status': 'stream_ended'})}\n\n"
    
    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


# Get current progress (polling alternative)
@app.get("/api/projects/{project_id}/progress/current")
async def get_current_progress(project_id: int):
    """Get current progress status (for polling instead of SSE)"""
    if project_id not in project_progress:
        return {
            "status": "unknown",
            "progress_percentage": 0,
            "message": "Project not found in progress tracker"
        }
    
    return project_progress[project_id]


# Project endpoints
@app.post("/api/projects", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(
    request: ProjectCreateRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """
    Create a new project from natural language prompt
    """
    try:
        # Create project in database
        project = Project(
            name=request.name,
            description=request.description,
            user_prompt=request.user_prompt,
            tech_stack={"requested": request.tech_stack} if request.tech_stack else None,
            status="pending"
        )
        db.add(project)
        db.commit()
        db.refresh(project)
        
        print(f"\n📦 Created project: {project.name} (ID: {project.id})")
        print(f"📝 Prompt: {request.user_prompt[:100]}...")
        print(f"🚀 Adding to background tasks...\n")
        
        # Generate project in background (without passing db)
        background_tasks.add_task(generate_project_files, project.id, request.user_prompt)
        
        return project
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error creating project: {str(e)}")


@app.get("/api/projects", response_model=ProjectListResponse)
async def list_projects(
    skip: int = 0,
    limit: int = 10,
    status_filter: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    List all projects with pagination
    """
    try:
        query = db.query(Project)
        
        if status_filter:
            query = query.filter(Project.status == status_filter)
        
        total = query.count()
        projects = query.order_by(Project.created_at.desc()).offset(skip).limit(limit).all()
        
        return ProjectListResponse(
            projects=projects,
            total=total,
            page=skip // limit + 1,
            page_size=limit
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing projects: {str(e)}")


@app.get("/api/projects/{project_id}", response_model=ProjectResponse)
async def get_project(project_id: int, db: Session = Depends(get_db)):
    """
    Get project details by ID
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    return project


@app.put("/api/projects/{project_id}", response_model=ProjectResponse)
async def update_project(
    project_id: int,
    request: ProjectUpdateRequest,
    db: Session = Depends(get_db)
):
    """
    Update project details
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    if request.name:
        project.name = request.name
    if request.description:
        project.description = request.description
    if request.status:
        project.status = request.status
    
    project.updated_at = datetime.now()  # Fixed: Using datetime.now()
    
    db.commit()
    db.refresh(project)
    
    return project


@app.delete("/api/projects/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(project_id: int, db: Session = Depends(get_db)):
    """
    Delete a project
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    db.delete(project)
    db.commit()
    
    return None


# Chat endpoint
@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    """
    Chat with AI assistant
    """
    try:
        # Save user message
        conversation = Conversation(
            project_id=request.project_id,
            role="user",
            message=request.message,
            meta_data=request.context  # Changed from metadata to meta_data
        )
        db.add(conversation)
        db.commit()
        
        # Get conversation history if project_id provided
        messages = []
        if request.project_id:
            history = db.query(Conversation).filter(
                Conversation.project_id == request.project_id
            ).order_by(Conversation.created_at.desc()).limit(10).all()
            
            for msg in reversed(history):
                messages.append({
                    "role": msg.role,
                    "content": msg.message
                })
        
        messages.append({"role": "user", "content": request.message})
        
        # Generate response
        response_text = llm_manager.generate(
            prompt=request.message,
            system_prompt="You are a helpful AI assistant for software development. Provide clear, concise, and actionable advice.",
            temperature=0.7
        )
        
        # Save assistant message
        assistant_conversation = Conversation(
            project_id=request.project_id,
            role="assistant",
            message=response_text,
            meta_data=None  # Changed from metadata to meta_data
        )
        db.add(assistant_conversation)
        db.commit()
        
        return ChatResponse(
            message=response_text,
            role="assistant",
            suggestions=["Create a new project", "Modify existing code", "Review code quality"]
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error in chat: {str(e)}")


# Code generation endpoint
@app.post("/api/generate-code", response_model=CodeGenerationResponse)
async def generate_code(request: CodeGenerationRequest):
    """
    Generate code from prompt
    """
    try:
        system_prompt = f"""You are an expert {request.file_type.value} programmer.
Generate clean, efficient, well-documented code following best practices."""
        
        if request.style_guide:
            system_prompt += f"\n\nStyle Guide: {request.style_guide}"
        
        full_prompt = request.prompt
        if request.context:
            full_prompt = f"Context:\n{request.context}\n\nTask:\n{request.prompt}"
        
        code = llm_manager.generate(
            prompt=full_prompt,
            system_prompt=system_prompt,
            temperature=0.2
        )
        
        # Extract code block
        import re
        code_blocks = re.findall(r'```.*?\n(.*?)```', code, re.DOTALL)
        if code_blocks:
            clean_code = code_blocks[0].strip()
        else:
            clean_code = code.strip()
        
        return CodeGenerationResponse(
            code=clean_code,
            file_type=request.file_type.value,
            explanation="Code generated successfully",
            dependencies=[],
            warnings=[]
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating code: {str(e)}")


# Get project files
@app.get("/api/projects/{project_id}/files")
async def get_project_files(project_id: int, db: Session = Depends(get_db)):
    """
    Get all files for a project
    """
    files = db.query(GeneratedFile).filter(
        GeneratedFile.project_id == project_id
    ).all()
    
    return [
        {
            "id": f.id,
            "path": f.file_path,
            "type": f.file_type,
            "content": f.content,
            "is_main": f.is_main_file
        }
        for f in files
    ]


# Test endpoint to manually regenerate project
@app.post("/api/projects/{project_id}/regenerate")
async def regenerate_project(project_id: int, db: Session = Depends(get_db)):
    """
    Manually trigger project regeneration (for testing/debugging)
    """
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Run generation synchronously for immediate feedback
    try:
        print(f"\n🔄 Manual regeneration triggered for project {project_id}")
        generate_project_files(project_id, project.user_prompt)
        
        # Refresh project
        db.refresh(project)
        
        return {
            "message": "Project regeneration completed",
            "status": project.status,
            "files_count": db.query(GeneratedFile).filter(GeneratedFile.project_id == project_id).count()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Regeneration failed: {str(e)}")


# Background task for project generation
def generate_project_files(project_id: int, user_prompt: str):
    """
    Background task to generate project files using agent workflow
    """
    # Create a new database session for background task
    from database.connection import SessionLocal
    db = SessionLocal()
    
    try:
        print(f"\n{'='*60}")
        print(f"🚀 Starting project generation for Project ID: {project_id}")
        print(f"{'='*60}\n")
        
        # Initialize progress
        project_progress[project_id] = {
            "status": "generating",
            "current_agent": "initializing",
            "progress_percentage": 0,
            "current_step": "Starting project generation",
            "steps_completed": [],
            "total_steps": 5,
            "start_time": datetime.now().isoformat(),
            "logs": [{"timestamp": datetime.now().isoformat(), "message": "🚀 Project generation started"}]
        }
        
        # Update project status
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            print(f"❌ Project {project_id} not found!")
            return
            
        project.status = "generating"
        db.commit()
        
        update_progress(project_id, step="Initialization", percentage=5, 
                       log="📊 Project initialized and ready")
        
        # Run agent workflow with progress updates
        print(f"🤖 Running AI agent workflow...")
        print(f"📝 User prompt: {user_prompt[:100]}...")
        
        # STEP 1: Planning
        update_progress(project_id, agent="Planner", step="Planning", percentage=20,
                       log="🎯 Planner Agent: Analyzing requirements...")
        print(f"🎯 Planning project...")
        
        # Call workflow (this will take time)
        result = agent_workflow.run(user_prompt)
        
        update_progress(project_id, step="Planning Complete", percentage=40,
                       log="✅ Planning complete - Architecture designed")
        
        # STEP 2: Code Generation
        update_progress(project_id, agent="Coder", step="Coding", percentage=50,
                       log="💻 Coder Agent: Generating code files...")
        print(f"💻 Generating code...")
        
        print(f"✅ Agent workflow completed!")
        print(f"📦 Result keys: {list(result.keys())}")
        
        # STEP 3: Review
        update_progress(project_id, agent="Reviewer", step="Reviewing", percentage=70,
                       log="🔍 Reviewer Agent: Checking code quality...")
        print(f"🔍 Reviewing code...")
        
        # Save generated files
        generated_files = result.get("generated_files", [])
        print(f"📁 Generated {len(generated_files)} files")
        
        if not generated_files:
            print(f"⚠️  Warning: No files were generated!")
            print(f"   Result: {result}")
            update_progress(project_id, status="failed", percentage=100,
                           log="❌ Failed: No files generated")
            project.status = "failed"
            db.commit()
            return
        
        update_progress(project_id, step="Saving Files", percentage=80,
                       log=f"💾 Saving {len(generated_files)} files to database...")
        
        for idx, file_data in enumerate(generated_files):
            file_path = file_data.get("path", f"file_{idx}.txt")
            print(f"  💾 Saving: {file_path}")
            
            gen_file = GeneratedFile(
                project_id=project_id,
                file_path=file_path,
                file_type=file_path.split(".")[-1] if "." in file_path else "txt",
                content=file_data.get("content", ""),
                is_main_file=(idx == 0)
            )
            db.add(gen_file)
        
        # Update project
        project.status = "completed"
        
        # Ensure tech_stack is always a dict
        tech_stack_data = result.get("project_plan", {}).get("tech_stack")
        if isinstance(tech_stack_data, list):
            project.tech_stack = {"technologies": tech_stack_data}
        elif isinstance(tech_stack_data, str):
            project.tech_stack = {"technologies": [tech_stack_data]}
        elif isinstance(tech_stack_data, dict):
            project.tech_stack = tech_stack_data
        else:
            project.tech_stack = {"technologies": ["Unknown"]}
        
        project.updated_at = datetime.now()
        
        db.commit()
        
        # Final progress update
        update_progress(project_id, status="completed", step="Complete", percentage=100,
                       log=f"✅ Project completed! Generated {len(generated_files)} files")
        
        print(f"\n{'='*60}")
        print(f"✅ Project {project_id} generated successfully!")
        print(f"   Files: {len(generated_files)}")
        print(f"   Status: completed")
        print(f"{'='*60}\n")
        
    except Exception as e:
        print(f"\n{'='*60}")
        print(f"❌ Error generating project {project_id}")
        print(f"{'='*60}")
        print(f"Error: {str(e)}")
        print(f"Type: {type(e).__name__}")
        
        import traceback
        print(f"\nFull traceback:")
        traceback.print_exc()
        print(f"{'='*60}\n")
        
        update_progress(project_id, status="failed", percentage=100,
                       log=f"❌ Error: {str(e)}")
        
        try:
            project = db.query(Project).filter(Project.id == project_id).first()
            if project:
                project.status = "failed"
                db.commit()
        except Exception as db_error:
            print(f"❌ Failed to update project status: {db_error}")
    
    finally:
        db.close()


# Error handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    print(f"❌ Unhandled exception: {exc}")
    import traceback
    traceback.print_exc()
    
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "detail": str(exc),
            "timestamp": datetime.now().isoformat()  # Convert to ISO string for JSON
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
