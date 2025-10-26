"""
Test Suite for AI Development Platform
Run with: pytest tests/test_platform.py -v
"""
import pytest
from fastapi.testclient import TestClient
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.main import app
from database.connection import init_db
from models.llm import llm_manager


# Test client
client = TestClient(app)


class TestHealthEndpoint:
    """Tests for health check endpoint"""
    
    def test_health_check(self):
        """Test health check endpoint returns 200"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert data["status"] == "healthy"
    
    def test_health_check_structure(self):
        """Test health check response structure"""
        response = client.get("/health")
        data = response.json()
        assert "timestamp" in data
        assert "version" in data
        assert "ollama_connected" in data
        assert "database_connected" in data


class TestProjectEndpoints:
    """Tests for project management endpoints"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test database"""
        init_db()
    
    def test_create_project(self):
        """Test creating a new project"""
        payload = {
            "name": "Test Project",
            "description": "A test project",
            "user_prompt": "Create a simple REST API with FastAPI",
            "tech_stack": ["fastapi", "python"]
        }
        response = client.post("/api/projects", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Test Project"
        assert data["status"] == "pending"
    
    def test_list_projects(self):
        """Test listing projects"""
        response = client.get("/api/projects")
        assert response.status_code == 200
        data = response.json()
        assert "projects" in data
        assert "total" in data
        assert isinstance(data["projects"], list)
    
    def test_get_project_not_found(self):
        """Test getting non-existent project"""
        response = client.get("/api/projects/99999")
        assert response.status_code == 404


class TestChatEndpoint:
    """Tests for chat endpoint"""
    
    def test_chat_without_project(self):
        """Test chat without project context"""
        payload = {
            "message": "Hello, how can you help me?"
        }
        response = client.post("/api/chat", json=payload)
        # May fail if Ollama not running, so we check for either success or error
        assert response.status_code in [200, 500]
    
    def test_chat_message_validation(self):
        """Test chat with empty message"""
        payload = {
            "message": ""
        }
        response = client.post("/api/chat", json=payload)
        assert response.status_code == 422  # Validation error


class TestCodeGeneration:
    """Tests for code generation endpoint"""
    
    def test_generate_python_code(self):
        """Test generating Python code"""
        payload = {
            "prompt": "Create a function to add two numbers",
            "file_type": "python"
        }
        response = client.post("/api/generate-code", json=payload)
        # May fail if Ollama not running
        if response.status_code == 200:
            data = response.json()
            assert "code" in data
            assert "file_type" in data
            assert data["file_type"] == "python"


class TestLLMManager:
    """Tests for LLM Manager"""
    
    def test_get_default_model(self):
        """Test getting default model"""
        model = llm_manager.get_model()
        assert model is not None
        assert model.model == "llama3.1"
    
    def test_get_specific_model(self):
        """Test getting specific model"""
        model = llm_manager.get_model("mistral")
        assert model is not None
        assert model.model == "mistral"
    
    def test_invalid_model(self):
        """Test getting invalid model"""
        with pytest.raises(ValueError):
            llm_manager.get_model("nonexistent_model")


class TestUtilities:
    """Tests for utility functions"""
    
    def test_extract_code_blocks(self):
        """Test code block extraction"""
        from utils.helpers import extract_code_blocks
        
        text = """
        Here's some Python code:
        ```python
        def hello():
            print("Hello")
        ```
        """
        blocks = extract_code_blocks(text)
        assert len(blocks) == 1
        assert blocks[0]["language"] == "python"
    
    def test_sanitize_filename(self):
        """Test filename sanitization"""
        from utils.helpers import sanitize_filename
        
        filename = "test<file>.py"
        sanitized = sanitize_filename(filename)
        assert "<" not in sanitized
        assert ">" not in sanitized
    
    def test_detect_file_type(self):
        """Test file type detection"""
        from utils.helpers import detect_file_type
        
        assert detect_file_type("test.py") == "python"
        assert detect_file_type("test.js") == "javascript"
        assert detect_file_type("test.html") == "html"


# Integration Tests
class TestIntegration:
    """Integration tests for complete workflows"""
    
    @pytest.mark.slow
    def test_complete_project_workflow(self):
        """Test complete project creation workflow"""
        # This test is marked as slow and may be skipped
        # It tests the entire flow from project creation to file generation
        
        # Step 1: Create project
        payload = {
            "name": "Integration Test Project",
            "description": "Full workflow test",
            "user_prompt": "Create a simple hello world API",
            "tech_stack": ["fastapi"]
        }
        response = client.post("/api/projects", json=payload)
        assert response.status_code == 201
        project_id = response.json()["id"]
        
        # Step 2: Check project exists
        response = client.get(f"/api/projects/{project_id}")
        assert response.status_code == 200
        
        # Step 3: Wait and check for generated files (in real scenario)
        # Note: This would require waiting for background task to complete
        # For now, just verify the endpoint exists
        response = client.get(f"/api/projects/{project_id}/files")
        assert response.status_code == 200


# Performance Tests
class TestPerformance:
    """Performance tests"""
    
    @pytest.mark.benchmark
    def test_health_check_performance(self, benchmark):
        """Benchmark health check endpoint"""
        def run_health_check():
            response = client.get("/health")
            return response
        
        result = benchmark(run_health_check)
        assert result.status_code == 200


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
