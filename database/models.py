"""
Database models for AI Development Platform
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, JSON, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class Project(Base):
    """Model for storing generated projects"""
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    user_prompt = Column(Text, nullable=False)
    tech_stack = Column(JSON)
    status = Column(String(50), default="pending")  # pending, generating, completed, failed
    created_at = Column(DateTime, default=lambda: datetime.now())  # Fixed: Using datetime.now()
    updated_at = Column(DateTime, default=lambda: datetime.now(), onupdate=lambda: datetime.now())  # Fixed
    
    # Relationships
    files = relationship("GeneratedFile", back_populates="project", cascade="all, delete-orphan")
    conversations = relationship("Conversation", back_populates="project", cascade="all, delete-orphan")


class GeneratedFile(Base):
    """Model for storing generated code files"""
    __tablename__ = "generated_files"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_type = Column(String(50))  # python, javascript, html, css, etc.
    content = Column(Text, nullable=False)
    is_main_file = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now())  # Fixed
    
    # Relationships
    project = relationship("Project", back_populates="files")


class Conversation(Base):
    """Model for storing conversation history"""
    __tablename__ = "conversations"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=True)
    role = Column(String(50), nullable=False)  # user, assistant, system
    message = Column(Text, nullable=False)
    meta_data = Column(JSON)  # Changed from 'metadata' to avoid SQLAlchemy conflict
    created_at = Column(DateTime, default=lambda: datetime.now())  # Fixed
    
    # Relationships
    project = relationship("Project", back_populates="conversations")


class Template(Base):
    """Model for storing reusable templates"""
    __tablename__ = "templates"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True)
    description = Column(Text)
    category = Column(String(100))  # web, api, data-analysis, ml, etc.
    tech_stack = Column(JSON)
    template_structure = Column(JSON)
    prompt_template = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=lambda: datetime.now())  # Fixed


class AgentExecution(Base):
    """Model for tracking agent execution logs"""
    __tablename__ = "agent_executions"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=True)
    agent_type = Column(String(100))  # planner, coder, reviewer, debugger
    input_data = Column(JSON)
    output_data = Column(JSON)
    status = Column(String(50))  # success, failed, in_progress
    error_message = Column(Text)
    execution_time = Column(Integer)  # in milliseconds
    created_at = Column(DateTime, default=lambda: datetime.now())  # Fixed
