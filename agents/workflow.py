"""
LangGraph Agents for AI Development Platform
"""
from typing import TypedDict, Annotated, Sequence, List, Dict, Any
from langgraph.graph import StateGraph, END
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, SystemMessage
import operator
from models.llm import llm_manager
import json
import re


class AgentState(TypedDict):
    """State for agent workflow"""
    messages: Annotated[Sequence[BaseMessage], operator.add]
    user_prompt: str
    project_plan: Dict[str, Any]
    generated_files: List[Dict[str, str]]
    current_file: Dict[str, str]
    review_feedback: List[str]
    iteration_count: int
    final_output: Dict[str, Any]


class PlannerAgent:
    """Agent for planning project structure and architecture"""
    
    def __init__(self, model_name: str = "llama3.1"):
        """Initialize planner agent"""
        self.llm = llm_manager.get_model(model_name)
    
    def plan(self, state: AgentState) -> AgentState:
        """
        Create project plan from user prompt
        
        Args:
            state: Current agent state
            
        Returns:
            Updated state with project plan
        """
        system_prompt = """You are an expert software architect. Create a detailed project plan.
        
        Given a user prompt, provide:
        1. Project structure (folders and files)
        2. Technology stack
        3. Key features to implement
        4. Database schema (if needed)
        5. API endpoints (if applicable)
        6. Step-by-step implementation plan
        
        Return a structured JSON plan."""
        
        user_prompt = state["user_prompt"]
        
        planning_prompt = f"""User Request: {user_prompt}

Create a comprehensive project plan. Include:
- Project name and description
- Folder structure
- List of files to create
- Technology stack
- Key features
- Implementation steps

Return as JSON with the following structure:
{{
    "project_name": "name",
    "description": "description",
    "tech_stack": ["tech1", "tech2"],
    "folder_structure": ["folder1", "folder2"],
    "files": [
        {{"path": "file1.py", "purpose": "description", "priority": 1}},
        {{"path": "file2.py", "purpose": "description", "priority": 2}}
    ],
    "features": ["feature1", "feature2"],
    "implementation_steps": ["step1", "step2"]
}}"""
        
        response = self.llm.generate(
            prompt=planning_prompt,
            system_prompt=system_prompt,
            temperature=0.3
        )
        
        # Parse JSON from response
        try:
            # Extract JSON from response
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                plan = json.loads(json_match.group())
            else:
                # Fallback plan
                plan = {
                    "project_name": "Generated Project",
                    "description": user_prompt,
                    "tech_stack": ["python", "fastapi"],
                    "files": [{"path": "main.py", "purpose": "Main application file", "priority": 1}],
                    "features": ["Basic functionality"],
                    "implementation_steps": ["Create main file", "Implement features"]
                }
        except:
            plan = {
                "project_name": "Generated Project",
                "description": user_prompt,
                "tech_stack": ["python"],
                "files": [{"path": "main.py", "purpose": "Main file", "priority": 1}],
                "features": ["Basic functionality"],
                "implementation_steps": ["Implementation"]
            }
        
        state["project_plan"] = plan
        state["messages"].append(AIMessage(content=f"Project plan created: {plan.get('project_name')}"))
        
        return state


class CoderAgent:
    """Agent for generating code files"""
    
    def __init__(self, model_name: str = "llama3.1"):
        """Initialize coder agent"""
        self.llm = llm_manager.get_model(model_name)
    
    def code(self, state: AgentState) -> AgentState:
        """
        Generate code for files in the project plan
        
        Args:
            state: Current agent state
            
        Returns:
            Updated state with generated files
        """
        system_prompt = """You are an expert programmer. Write clean, efficient, well-documented code.
        
        Follow best practices:
        - Use type hints
        - Add docstrings
        - Handle errors properly
        - Write modular code
        - Include comments for complex logic
        
        Generate production-ready code."""
        
        project_plan = state["project_plan"]
        files_to_generate = project_plan.get("files", [])
        generated_files = []
        
        for file_info in files_to_generate[:5]:  # Limit to 5 files for demo
            file_path = file_info.get("path", "main.py")
            file_purpose = file_info.get("purpose", "")
            
            coding_prompt = f"""Project: {project_plan.get('project_name')}
Description: {project_plan.get('description')}
Tech Stack: {', '.join(project_plan.get('tech_stack', []))}

Create file: {file_path}
Purpose: {file_purpose}

Features to implement:
{chr(10).join(f'- {f}' for f in project_plan.get('features', []))}

Generate complete, production-ready code for this file."""
            
            code_response = self.llm.generate(
                prompt=coding_prompt,
                system_prompt=system_prompt,
                temperature=0.2
            )
            
            # Extract code from response
            code_blocks = re.findall(r'```(?:python|javascript|html|css|json)?\n(.*?)```', code_response, re.DOTALL)
            if code_blocks:
                code = code_blocks[0].strip()
            else:
                code = code_response.strip()
            
            generated_files.append({
                "path": file_path,
                "content": code,
                "purpose": file_purpose
            })
        
        state["generated_files"] = generated_files
        state["messages"].append(AIMessage(content=f"Generated {len(generated_files)} files"))
        
        return state


class ReviewerAgent:
    """Agent for reviewing and improving generated code"""
    
    def __init__(self, model_name: str = "mistral"):
        """Initialize reviewer agent"""
        self.llm = llm_manager.get_model(model_name)
    
    def review(self, state: AgentState) -> AgentState:
        """
        Review generated code and provide feedback
        
        Args:
            state: Current agent state
            
        Returns:
            Updated state with review feedback
        """
        system_prompt = """You are a senior code reviewer. Review code for:
        
        1. Code quality and best practices
        2. Security vulnerabilities
        3. Performance issues
        4. Error handling
        5. Documentation completeness
        6. Type safety
        
        Provide constructive feedback and suggestions for improvement."""
        
        generated_files = state.get("generated_files", [])
        feedback_list = []
        
        for file_data in generated_files[:3]:  # Review first 3 files
            file_path = file_data.get("path")
            code = file_data.get("content")
            
            review_prompt = f"""Review this code:

File: {file_path}

```
{code[:2000]}  
```

Provide:
1. Overall quality rating (1-10)
2. Key issues found
3. Suggestions for improvement
4. Security concerns (if any)

Be concise and specific."""
            
            review_response = self.llm.generate(
                prompt=review_prompt,
                system_prompt=system_prompt,
                temperature=0.3
            )
            
            feedback_list.append({
                "file": file_path,
                "review": review_response
            })
        
        state["review_feedback"] = feedback_list
        state["messages"].append(AIMessage(content=f"Code review completed for {len(feedback_list)} files"))
        
        return state


class AgentWorkflow:
    """Orchestrates the agent workflow using LangGraph"""
    
    def __init__(self):
        """Initialize agent workflow"""
        self.planner = PlannerAgent()
        self.coder = CoderAgent()
        self.reviewer = ReviewerAgent()
        self.graph = self._build_graph()
    
    def _build_graph(self) -> StateGraph:
        """
        Build the agent workflow graph
        
        Returns:
            Compiled StateGraph
        """
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("planner", self._planner_node)
        workflow.add_node("coder", self._coder_node)
        workflow.add_node("reviewer", self._reviewer_node)
        workflow.add_node("finalizer", self._finalizer_node)
        
        # Add edges
        workflow.set_entry_point("planner")
        workflow.add_edge("planner", "coder")
        workflow.add_edge("coder", "reviewer")
        workflow.add_edge("reviewer", "finalizer")
        workflow.add_edge("finalizer", END)
        
        return workflow.compile()
    
    def _planner_node(self, state: AgentState) -> AgentState:
        """Planner node"""
        print("🎯 Planning project...")
        return self.planner.plan(state)
    
    def _coder_node(self, state: AgentState) -> AgentState:
        """Coder node"""
        print("💻 Generating code...")
        return self.coder.code(state)
    
    def _reviewer_node(self, state: AgentState) -> AgentState:
        """Reviewer node"""
        print("🔍 Reviewing code...")
        return self.reviewer.review(state)
    
    def _finalizer_node(self, state: AgentState) -> AgentState:
        """Finalizer node"""
        print("✅ Finalizing project...")
        
        state["final_output"] = {
            "project_plan": state.get("project_plan"),
            "generated_files": state.get("generated_files"),
            "review_feedback": state.get("review_feedback"),
            "status": "completed"
        }
        
        return state
    
    def run(self, user_prompt: str) -> Dict[str, Any]:
        """
        Run the complete agent workflow
        
        Args:
            user_prompt: User's project description
            
        Returns:
            Final output with generated project
        """
        initial_state = {
            "messages": [HumanMessage(content=user_prompt)],
            "user_prompt": user_prompt,
            "project_plan": {},
            "generated_files": [],
            "current_file": {},
            "review_feedback": [],
            "iteration_count": 0,
            "final_output": {}
        }
        
        # Run the workflow
        final_state = self.graph.invoke(initial_state)
        
        return final_state.get("final_output", {})


# Global workflow instance
agent_workflow = AgentWorkflow()
