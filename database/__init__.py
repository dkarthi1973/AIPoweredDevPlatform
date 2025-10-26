"""
Database Initialization Script
"""
from database.connection import init_db, engine
from database.models import Base, Project, GeneratedFile, Conversation, Template, AgentExecution
from sqlalchemy.orm import Session
from datetime import datetime


def create_sample_templates(session: Session):
    """Create sample templates for common project types"""
    
    templates = [
        {
            "name": "REST API with FastAPI",
            "description": "Production-ready REST API with authentication and database",
            "category": "api",
            "tech_stack": ["fastapi", "sqlalchemy", "pydantic", "jwt"],
            "template_structure": {
                "folders": ["api", "models", "database", "auth", "tests"],
                "files": [
                    "main.py",
                    "models/schemas.py",
                    "database/connection.py",
                    "auth/jwt_handler.py",
                    "requirements.txt"
                ]
            },
            "prompt_template": "Create a REST API with {features} using FastAPI"
        },
        {
            "name": "React Web Application",
            "description": "Modern React application with routing and state management",
            "category": "web",
            "tech_stack": ["react", "typescript", "react-router", "redux"],
            "template_structure": {
                "folders": ["src/components", "src/pages", "src/store", "src/utils"],
                "files": [
                    "src/App.tsx",
                    "src/index.tsx",
                    "package.json",
                    "tsconfig.json"
                ]
            },
            "prompt_template": "Create a React web app with {features}"
        },
        {
            "name": "Data Analysis Pipeline",
            "description": "Python data analysis with pandas and visualization",
            "category": "data-analysis",
            "tech_stack": ["python", "pandas", "matplotlib", "jupyter"],
            "template_structure": {
                "folders": ["data", "notebooks", "scripts", "output"],
                "files": [
                    "analyze.py",
                    "requirements.txt",
                    "README.md"
                ]
            },
            "prompt_template": "Create a data analysis pipeline for {data_source}"
        },
        {
            "name": "Machine Learning Model",
            "description": "ML model training and inference pipeline",
            "category": "ml",
            "tech_stack": ["python", "scikit-learn", "tensorflow", "mlflow"],
            "template_structure": {
                "folders": ["models", "data", "training", "inference"],
                "files": [
                    "train.py",
                    "predict.py",
                    "requirements.txt"
                ]
            },
            "prompt_template": "Create an ML model for {task}"
        },
        {
            "name": "CLI Tool",
            "description": "Command-line interface tool with argparse",
            "category": "utility",
            "tech_stack": ["python", "click", "rich"],
            "template_structure": {
                "folders": ["cli", "utils", "tests"],
                "files": [
                    "cli/main.py",
                    "setup.py",
                    "requirements.txt"
                ]
            },
            "prompt_template": "Create a CLI tool that {functionality}"
        }
    ]
    
    for template_data in templates:
        template = Template(**template_data)
        session.add(template)
    
    session.commit()
    print(f"✅ Created {len(templates)} sample templates")


def main():
    """Initialize database and create sample data"""
    print("🔧 Initializing database...")
    
    # Create all tables
    init_db()
    
    # Create session
    session = Session(bind=engine)
    
    try:
        # Check if templates already exist
        existing_templates = session.query(Template).count()
        
        if existing_templates == 0:
            print("📝 Creating sample templates...")
            create_sample_templates(session)
        else:
            print(f"ℹ️  Found {existing_templates} existing templates")
        
        print("✅ Database initialization completed!")
        
    except Exception as e:
        print(f"❌ Error during initialization: {e}")
        session.rollback()
    finally:
        session.close()


if __name__ == "__main__":
    main()
