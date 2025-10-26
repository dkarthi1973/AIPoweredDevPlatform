# AI Development Platform - System Architecture

## High-Level System Architecture

```mermaid
graph TB
    subgraph "Client Layer"
        UI[Streamlit Web UI]
        API_Client[API Clients / External Apps]
    end

    subgraph "API Layer"
        FastAPI[FastAPI Server]
        Routes[API Routes]
        Middleware[CORS & Error Handling]
    end

    subgraph "Agent System"
        Workflow[Agent Workflow Orchestrator]
        Planner[Planner Agent<br/>- Analyzes requirements<br/>- Designs architecture<br/>- Plans tech stack]
        Coder[Coder Agent<br/>- Generates code<br/>- Creates files<br/>- Implements features]
        Reviewer[Reviewer Agent<br/>- Reviews code quality<br/>- Checks best practices<br/>- Suggests improvements]
    end

    subgraph "LLM Layer"
        LLM_Manager[LLM Manager]
        Ollama[Ollama Server<br/>localhost:11434]
        Llama[Llama 3.1 Model]
        Mistral[Mistral Model]
    end

    subgraph "Data Layer"
        DB[(SQLite Database)]
        Models[Data Models<br/>- Projects<br/>- Files<br/>- Conversations<br/>- Executions]
    end

    subgraph "Storage Layer"
        FileSystem[File System<br/>- Generated Code<br/>- Templates<br/>- Resources]
    end

    %% Client to API
    UI -->|HTTP/REST| FastAPI
    API_Client -->|HTTP/REST| FastAPI

    %% API to Routes
    FastAPI --> Routes
    Routes --> Middleware

    %% Routes to Components
    Routes -->|Create Project| Workflow
    Routes -->|Generate Code| LLM_Manager
    Routes -->|Query Data| DB

    %% Workflow to Agents
    Workflow -->|1. Plan| Planner
    Workflow -->|2. Code| Coder
    Workflow -->|3. Review| Reviewer

    %% Agents to LLM
    Planner -->|Request Planning| LLM_Manager
    Coder -->|Request Code Gen| LLM_Manager
    Reviewer -->|Request Review| LLM_Manager

    %% LLM Manager to Models
    LLM_Manager -->|API Call| Ollama
    Ollama -->|Load Model| Llama
    Ollama -->|Load Model| Mistral

    %% Data Persistence
    Workflow -->|Save Results| DB
    Workflow -->|Store Files| FileSystem
    Routes -->|CRUD Operations| DB

    %% Database Models
    DB -->|Schema| Models

    style UI fill:#e1f5ff
    style FastAPI fill:#fff4e1
    style Workflow fill:#e8f5e9
    style Planner fill:#f3e5f5
    style Coder fill:#f3e5f5
    style Reviewer fill:#f3e5f5
    style Ollama fill:#fff3e0
    style DB fill:#fce4ec
```

## Component Interaction Flow

```mermaid
sequenceDiagram
    participant User
    participant UI as Streamlit UI
    participant API as FastAPI
    participant Workflow as Agent Workflow
    participant Planner as Planner Agent
    participant Coder as Coder Agent
    participant Reviewer as Reviewer Agent
    participant LLM as Ollama LLM
    participant DB as Database

    User->>UI: Create Project
    UI->>API: POST /api/projects
    API->>DB: Save Project (pending)
    API->>Workflow: Start Generation (async)
    API-->>UI: 201 Created
    UI-->>User: Project Created

    Note over Workflow,DB: Background Processing

    Workflow->>DB: Update status: generating
    
    Workflow->>Planner: Analyze Requirements
    Planner->>LLM: Planning Prompt
    LLM-->>Planner: Architecture Plan
    Planner-->>Workflow: Project Plan

    Workflow->>Coder: Generate Code
    loop For Each Component
        Coder->>LLM: Code Generation Prompt
        LLM-->>Coder: Generated Code
    end
    Coder-->>Workflow: All Files

    Workflow->>Reviewer: Review Code
    Reviewer->>LLM: Review Prompt
    LLM-->>Reviewer: Review Feedback
    Reviewer-->>Workflow: Quality Report

    Workflow->>DB: Save Files
    Workflow->>DB: Update status: completed
    
    User->>UI: View Project
    UI->>API: GET /api/projects/{id}
    API->>DB: Query Project
    DB-->>API: Project Data
    API-->>UI: Project Details
    UI-->>User: Show Files
```

## Agent Workflow Detail

```mermaid
graph LR
    A[User Request] --> B[Agent Workflow]
    
    B --> C[Planner Agent]
    C --> C1[Analyze Requirements]
    C1 --> C2[Design Architecture]
    C2 --> C3[Select Tech Stack]
    C3 --> C4[Create Plan]
    
    C4 --> D[Coder Agent]
    D --> D1[Generate Backend]
    D --> D2[Generate Frontend]
    D --> D3[Generate Database]
    D --> D4[Generate Docs]
    
    D1 --> E[Reviewer Agent]
    D2 --> E
    D3 --> E
    D4 --> E
    
    E --> E1[Quality Check]
    E1 --> E2[Security Review]
    E2 --> E3[Best Practices]
    E3 --> E4[Suggestions]
    
    E4 --> F[Final Output]
    
    style A fill:#e1f5ff
    style B fill:#e8f5e9
    style C fill:#f3e5f5
    style D fill:#fff4e1
    style E fill:#fce4ec
    style F fill:#e8f5e9
```

## Database Schema

```mermaid
erDiagram
    PROJECTS ||--o{ GENERATED_FILES : contains
    PROJECTS ||--o{ CONVERSATIONS : has
    PROJECTS ||--o{ AGENT_EXECUTIONS : logs
    
    PROJECTS {
        int id PK
        string name
        string description
        text user_prompt
        json tech_stack
        string status
        datetime created_at
        datetime updated_at
    }
    
    GENERATED_FILES {
        int id PK
        int project_id FK
        string file_path
        string file_type
        text content
        boolean is_main_file
        datetime created_at
    }
    
    CONVERSATIONS {
        int id PK
        int project_id FK
        string role
        text message
        json meta_data
        datetime created_at
    }
    
    AGENT_EXECUTIONS {
        int id PK
        int project_id FK
        string agent_type
        json input_data
        json output_data
        string status
        text error_message
        int execution_time
        datetime created_at
    }
    
    TEMPLATES {
        int id PK
        string name
        text description
        string category
        json tech_stack
        json template_structure
        text prompt_template
        boolean is_active
        datetime created_at
    }
```

## Technology Stack

```mermaid
graph TB
    subgraph "Frontend"
        ST[Streamlit]
        HTML[HTML/CSS]
        JS[JavaScript]
    end
    
    subgraph "Backend"
        FA[FastAPI]
        PY[Python 3.8+]
        UV[Uvicorn]
    end
    
    subgraph "AI/ML"
        OL[Ollama]
        L3[Llama 3.1]
        MI[Mistral]
    end
    
    subgraph "Database"
        SQL[SQLite]
        SA[SQLAlchemy ORM]
    end
    
    subgraph "Libraries"
        PD[Pydantic]
        REQ[Requests]
        JSON[JSON]
    end
    
    ST --> FA
    FA --> UV
    FA --> SA
    FA --> OL
    SA --> SQL
    OL --> L3
    OL --> MI
    FA --> PD
    
    style ST fill:#e1f5ff
    style FA fill:#fff4e1
    style OL fill:#fff3e0
    style SQL fill:#fce4ec
```

## Deployment Architecture

```mermaid
graph TB
    subgraph "Local Development"
        DEV[Developer Machine]
        OLL[Ollama Service]
        BACK[Backend Server<br/>Port 8000]
        FRONT[Frontend Server<br/>Port 8501]
        DB[SQLite Database]
        
        DEV --> BACK
        DEV --> FRONT
        BACK --> OLL
        BACK --> DB
        FRONT --> BACK
    end
    
    subgraph "Production (Optional)"
        LB[Load Balancer]
        API1[FastAPI Instance 1]
        API2[FastAPI Instance 2]
        OLLPROD[Ollama Cluster]
        DBPROD[(PostgreSQL)]
        REDIS[(Redis Cache)]
        
        LB --> API1
        LB --> API2
        API1 --> OLLPROD
        API2 --> OLLPROD
        API1 --> DBPROD
        API2 --> DBPROD
        API1 --> REDIS
        API2 --> REDIS
    end
    
    style DEV fill:#e1f5ff
    style BACK fill:#fff4e1
    style FRONT fill:#e8f5e9
    style OLL fill:#fff3e0
```

## How to View These Diagrams

### Option 1: Online Mermaid Editor
1. Copy any diagram above
2. Visit: https://mermaid.live/
3. Paste and view

### Option 2: VSCode Extension
1. Install "Markdown Preview Mermaid Support" extension
2. Open this file in VSCode
3. Use "Markdown: Open Preview" (Ctrl+Shift+V)

### Option 3: GitHub
- GitHub automatically renders Mermaid diagrams in markdown files

### Option 4: CLI Tool
```bash
npm install -g @mermaid-js/mermaid-cli
mmdc -i architecture.md -o architecture.png
```

## Architecture Highlights

### Scalability
- Async background processing
- Database connection pooling
- Stateless API design
- Horizontal scaling ready

### Security
- No external API calls
- Local LLM processing
- CORS configuration
- Input validation

### Reliability
- Error handling at every layer
- Transaction management
- Retry mechanisms
- Comprehensive logging

### Performance
- Database indexing
- Response caching potential
- Optimized LLM prompts
- Efficient file handling
