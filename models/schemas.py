"""
Pydantic schemas for API request/response validation
"""
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class ProjectStatus(str, Enum):
    """Project status enumeration"""
    PENDING = "pending"
    GENERATING = "generating"
    COMPLETED = "completed"
    FAILED = "failed"


class AgentType(str, Enum):
    """Agent type enumeration"""
    PLANNER = "planner"
    CODER = "coder"
    REVIEWER = "reviewer"
    DEBUGGER = "debugger"
    OPTIMIZER = "optimizer"


class FileType(str, Enum):
    """File type enumeration"""
    PYTHON = "python"
    JAVASCRIPT = "javascript"
    HTML = "html"
    CSS = "css"
    JSON = "json"
    MARKDOWN = "markdown"
    SQL = "sql"


# Request Schemas
class ProjectCreateRequest(BaseModel):
    """Schema for creating a new project"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    user_prompt: str = Field(..., min_length=10)
    tech_stack: Optional[List[str]] = None
    
    model_config = ConfigDict(json_schema_extra={
        "example": {
            "name": "E-commerce Dashboard",
            "description": "Admin dashboard for managing products",
            "user_prompt": "Create a full-stack e-commerce admin dashboard with product management, user authentication, and analytics",
            "tech_stack": ["fastapi", "react", "postgresql"]
        }
    })


class ChatRequest(BaseModel):
    """Schema for chat requests"""
    message: str = Field(..., min_length=1)
    project_id: Optional[int] = None
    context: Optional[Dict[str, Any]] = None


class CodeGenerationRequest(BaseModel):
    """Schema for code generation requests"""
    prompt: str = Field(..., min_length=10)
    file_type: FileType
    context: Optional[str] = None
    style_guide: Optional[str] = None


class ProjectUpdateRequest(BaseModel):
    """Schema for updating a project"""
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[ProjectStatus] = None


# Response Schemas
class GeneratedFileResponse(BaseModel):
    """Schema for generated file response"""
    id: int
    project_id: int
    file_path: str
    file_type: str
    content: str
    is_main_file: bool
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class ProjectResponse(BaseModel):
    """Schema for project response"""
    id: int
    name: str
    description: Optional[str]
    user_prompt: str
    tech_stack: Optional[Dict[str, Any]]
    status: str
    created_at: datetime
    updated_at: datetime
    files: Optional[List[GeneratedFileResponse]] = None
    
    model_config = ConfigDict(from_attributes=True)


class ConversationResponse(BaseModel):
    """Schema for conversation response"""
    id: int
    project_id: Optional[int]
    role: str
    message: str
    meta_data: Optional[Dict[str, Any]]  # Changed from 'metadata' to match model
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class ChatResponse(BaseModel):
    """Schema for chat response"""
    message: str
    role: str = "assistant"
    metadata: Optional[Dict[str, Any]] = None
    suggestions: Optional[List[str]] = None


class CodeGenerationResponse(BaseModel):
    """Schema for code generation response"""
    code: str
    file_type: str
    explanation: str
    dependencies: Optional[List[str]] = None
    warnings: Optional[List[str]] = None


class AgentExecutionResponse(BaseModel):
    """Schema for agent execution response"""
    id: int
    agent_type: str
    status: str
    output_data: Optional[Dict[str, Any]]
    error_message: Optional[str]
    execution_time: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class ProjectListResponse(BaseModel):
    """Schema for project list response"""
    projects: List[ProjectResponse]
    total: int
    page: int
    page_size: int


class HealthCheckResponse(BaseModel):
    """Schema for health check response"""
    status: str
    timestamp: datetime
    version: str
    ollama_connected: bool
    database_connected: bool


class ErrorResponse(BaseModel):
    """Schema for error response"""
    error: str
    detail: Optional[str] = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now())  # Fixed: Using datetime.now()
