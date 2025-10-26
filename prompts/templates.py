"""
Prompt Templates for Different Project Types
"""

PROMPT_TEMPLATES = {
    "rest_api": {
        "system": """You are an expert backend developer specializing in REST API development.
        Create production-ready APIs with:
        - Proper error handling
        - Input validation
        - Authentication/Authorization
        - Database integration
        - API documentation
        - Logging and monitoring
        - CORS configuration
        Follow REST best practices and include complete, working code.""",
        
        "template": """Create a REST API with the following specifications:

Project Name: {project_name}
Description: {description}

Requirements:
{requirements}

Tech Stack: {tech_stack}

Include:
1. Main application file with API endpoints
2. Data models/schemas
3. Database connection and models
4. Authentication if needed
5. Error handling
6. Configuration management
7. Requirements.txt
8. README.md with setup instructions

Generate complete, production-ready code for each file."""
    },
    
    "web_app": {
        "system": """You are an expert full-stack developer.
        Create modern, responsive web applications with:
        - Clean, maintainable code
        - Component-based architecture
        - State management
        - Routing
        - API integration
        - Responsive design
        - Accessibility
        Follow modern web development best practices.""",
        
        "template": """Create a web application with:

Project Name: {project_name}
Description: {description}

Features:
{features}

Tech Stack: {tech_stack}

Include:
1. Frontend components
2. Routing configuration
3. State management
4. API integration layer
5. Styling (CSS/SCSS)
6. Configuration files
7. Package.json or requirements
8. README.md

Make it responsive and user-friendly."""
    },
    
    "data_analysis": {
        "system": """You are an expert data scientist and analyst.
        Create data analysis pipelines with:
        - Data loading and preprocessing
        - Exploratory data analysis
        - Statistical analysis
        - Visualizations
        - Report generation
        - Clean, documented code
        Follow data science best practices.""",
        
        "template": """Create a data analysis pipeline for:

Project Name: {project_name}
Description: {description}

Data Source: {data_source}
Analysis Goals: {goals}

Tech Stack: {tech_stack}

Include:
1. Data loading script
2. Data preprocessing/cleaning
3. Exploratory analysis
4. Statistical analysis
5. Visualization generation
6. Report generation
7. Requirements.txt
8. README.md with usage

Make code modular and well-documented."""
    },
    
    "ml_model": {
        "system": """You are an expert machine learning engineer.
        Create ML pipelines with:
        - Data preprocessing
        - Feature engineering
        - Model training
        - Model evaluation
        - Hyperparameter tuning
        - Model deployment code
        - MLOps best practices
        Follow ML engineering best practices.""",
        
        "template": """Create a machine learning project for:

Project Name: {project_name}
Description: {description}

Task: {ml_task}
Dataset: {dataset_info}

Tech Stack: {tech_stack}

Include:
1. Data preprocessing pipeline
2. Feature engineering
3. Model training script
4. Model evaluation
5. Hyperparameter tuning
6. Inference/prediction script
7. Model serialization
8. Requirements.txt
9. README.md with model details

Use best practices for reproducibility."""
    },
    
    "cli_tool": {
        "system": """You are an expert in building command-line tools.
        Create CLI tools with:
        - Clean command structure
        - Argument parsing
        - Help documentation
        - Error handling
        - Configuration management
        - Testing
        Follow CLI development best practices.""",
        
        "template": """Create a command-line tool for:

Project Name: {project_name}
Description: {description}

Commands:
{commands}

Tech Stack: {tech_stack}

Include:
1. Main CLI application
2. Command implementations
3. Argument parser setup
4. Configuration handling
5. Help documentation
6. Error handling
7. Tests
8. Setup.py or equivalent
9. README.md

Make it user-friendly with good help text."""
    },
    
    "microservice": {
        "system": """You are an expert in microservices architecture.
        Create microservices with:
        - Single responsibility
        - RESTful or gRPC API
        - Database per service
        - Health checks
        - Logging
        - Docker support
        - Service discovery ready
        Follow microservices best practices.""",
        
        "template": """Create a microservice for:

Project Name: {project_name}
Description: {description}

Responsibilities:
{responsibilities}

Tech Stack: {tech_stack}

Include:
1. Service implementation
2. API endpoints/handlers
3. Data models
4. Database connection
5. Health check endpoint
6. Dockerfile
7. Docker-compose (if needed)
8. Configuration
9. Requirements.txt
10. README.md

Design for scalability and maintainability."""
    },
    
    "scraper": {
        "system": """You are an expert in web scraping and data extraction.
        Create web scrapers with:
        - Respect for robots.txt
        - Rate limiting
        - Error handling
        - Data validation
        - Multiple output formats
        - Logging
        Follow ethical scraping practices.""",
        
        "template": """Create a web scraper for:

Project Name: {project_name}
Description: {description}

Target Sites: {target_sites}
Data to Extract: {data_fields}

Tech Stack: {tech_stack}

Include:
1. Main scraper implementation
2. Data extraction logic
3. Data validation
4. Storage/export functions
5. Rate limiting
6. Error handling
7. Configuration
8. Requirements.txt
9. README.md with usage

Implement ethical scraping practices."""
    },
    
    "discord_bot": {
        "system": """You are an expert in creating Discord bots.
        Create Discord bots with:
        - Command handling
        - Event listeners
        - Error handling
        - Database integration if needed
        - Rate limiting
        - Modular design
        Follow Discord bot best practices.""",
        
        "template": """Create a Discord bot with:

Project Name: {project_name}
Description: {description}

Features:
{features}

Commands:
{commands}

Tech Stack: {tech_stack}

Include:
1. Main bot file
2. Command handlers
3. Event listeners
4. Configuration
5. Database models (if needed)
6. Utility functions
7. Requirements.txt
8. README.md with setup

Use discord.py best practices."""
    },
    
    "automation_script": {
        "system": """You are an expert in automation and scripting.
        Create automation scripts with:
        - Clear workflow
        - Error handling
        - Logging
        - Configuration
        - Scheduling support
        - Documentation
        Make scripts maintainable and reliable.""",
        
        "template": """Create an automation script for:

Project Name: {project_name}
Description: {description}

Tasks to Automate:
{tasks}

Tech Stack: {tech_stack}

Include:
1. Main automation script
2. Task implementations
3. Configuration file
4. Logging setup
5. Error handling
6. Scheduling instructions
7. Requirements.txt
8. README.md

Make it robust and well-documented."""
    },
    
    "dashboard": {
        "system": """You are an expert in creating data dashboards.
        Create dashboards with:
        - Interactive visualizations
        - Real-time data
        - Filtering and sorting
        - Responsive layout
        - Performance optimization
        - Clean design
        Follow dashboard design best practices.""",
        
        "template": """Create a data dashboard for:

Project Name: {project_name}
Description: {description}

Data Source: {data_source}
Metrics to Display: {metrics}

Tech Stack: {tech_stack}

Include:
1. Dashboard application
2. Data loading/processing
3. Visualization components
4. Layout configuration
5. Styling
6. Configuration
7. Requirements.txt
8. README.md

Make it interactive and visually appealing."""
    }
}


def get_prompt_template(project_type: str) -> dict:
    """
    Get prompt template for project type
    
    Args:
        project_type: Type of project
        
    Returns:
        Dict with system and template prompts
    """
    return PROMPT_TEMPLATES.get(project_type, PROMPT_TEMPLATES["rest_api"])


def format_prompt(
    project_type: str,
    project_name: str,
    description: str,
    tech_stack: list,
    **kwargs
) -> tuple:
    """
    Format prompt template with project details
    
    Args:
        project_type: Type of project
        project_name: Name of project
        description: Project description
        tech_stack: List of technologies
        **kwargs: Additional template variables
        
    Returns:
        Tuple of (system_prompt, user_prompt)
    """
    template = get_prompt_template(project_type)
    
    # Format tech stack
    tech_stack_str = ", ".join(tech_stack) if tech_stack else "Python"
    
    # Prepare template variables
    template_vars = {
        "project_name": project_name,
        "description": description,
        "tech_stack": tech_stack_str,
    }
    template_vars.update(kwargs)
    
    # Fill in missing required variables with defaults
    required_vars = {
        "requirements": description,
        "features": description,
        "data_source": "Not specified",
        "goals": "General analysis",
        "ml_task": "Classification/Regression",
        "dataset_info": "To be provided",
        "commands": "Standard commands",
        "responsibilities": description,
        "target_sites": "To be specified",
        "data_fields": "To be determined",
        "tasks": description,
        "metrics": "Standard metrics"
    }
    
    for key, default_value in required_vars.items():
        if key not in template_vars:
            template_vars[key] = default_value
    
    # Format the prompts
    system_prompt = template["system"]
    user_prompt = template["template"].format(**template_vars)
    
    return system_prompt, user_prompt
