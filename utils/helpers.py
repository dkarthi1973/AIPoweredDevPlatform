"""
Utility functions for the AI Development Platform
"""
import os
import re
import json
from typing import Dict, List, Optional, Any
from pathlib import Path
import zipfile
import io


def extract_code_blocks(text: str) -> List[Dict[str, str]]:
    """
    Extract code blocks from markdown-formatted text
    
    Args:
        text: Text containing code blocks
        
    Returns:
        List of dicts with 'language' and 'code' keys
    """
    pattern = r'```(\w+)?\n(.*?)```'
    matches = re.findall(pattern, text, re.DOTALL)
    
    code_blocks = []
    for lang, code in matches:
        code_blocks.append({
            'language': lang or 'text',
            'code': code.strip()
        })
    
    return code_blocks


def format_python_code(code: str) -> str:
    """
    Format Python code using basic formatting rules
    
    Args:
        code: Python code string
        
    Returns:
        Formatted code
    """
    try:
        # Remove extra blank lines
        lines = code.split('\n')
        formatted_lines = []
        prev_blank = False
        
        for line in lines:
            is_blank = not line.strip()
            if is_blank and prev_blank:
                continue
            formatted_lines.append(line)
            prev_blank = is_blank
        
        return '\n'.join(formatted_lines)
    except Exception as e:
        print(f"Error formatting code: {e}")
        return code


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename to remove invalid characters
    
    Args:
        filename: Original filename
        
    Returns:
        Sanitized filename
    """
    # Remove invalid characters
    sanitized = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Remove leading/trailing spaces and dots
    sanitized = sanitized.strip('. ')
    return sanitized


def create_project_structure(project_path: str, structure: Dict[str, Any]) -> None:
    """
    Create project folder structure
    
    Args:
        project_path: Root path for project
        structure: Dict with 'folders' and 'files' keys
    """
    project_root = Path(project_path)
    project_root.mkdir(parents=True, exist_ok=True)
    
    # Create folders
    for folder in structure.get('folders', []):
        folder_path = project_root / folder
        folder_path.mkdir(parents=True, exist_ok=True)
    
    # Create empty files
    for file in structure.get('files', []):
        file_path = project_root / file
        file_path.parent.mkdir(parents=True, exist_ok=True)
        if not file_path.exists():
            file_path.touch()


def save_generated_files(project_path: str, files: List[Dict[str, str]]) -> List[str]:
    """
    Save generated files to disk
    
    Args:
        project_path: Root path for project
        files: List of dicts with 'path' and 'content' keys
        
    Returns:
        List of created file paths
    """
    created_files = []
    project_root = Path(project_path)
    project_root.mkdir(parents=True, exist_ok=True)
    
    for file_data in files:
        file_path = project_root / file_data['path']
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(file_data['content'])
        
        created_files.append(str(file_path))
    
    return created_files


def create_zip_archive(project_path: str, output_path: Optional[str] = None) -> str:
    """
    Create a ZIP archive of the project
    
    Args:
        project_path: Path to project directory
        output_path: Optional output path for ZIP file
        
    Returns:
        Path to created ZIP file
    """
    if output_path is None:
        output_path = f"{project_path}.zip"
    
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        project_root = Path(project_path)
        
        for file_path in project_root.rglob('*'):
            if file_path.is_file():
                arcname = file_path.relative_to(project_root.parent)
                zipf.write(file_path, arcname)
    
    return output_path


def detect_file_type(filename: str) -> str:
    """
    Detect file type from filename extension
    
    Args:
        filename: Name of file
        
    Returns:
        File type identifier
    """
    ext = Path(filename).suffix.lower()
    
    type_map = {
        '.py': 'python',
        '.js': 'javascript',
        '.jsx': 'javascript',
        '.ts': 'typescript',
        '.tsx': 'typescript',
        '.html': 'html',
        '.css': 'css',
        '.json': 'json',
        '.md': 'markdown',
        '.sql': 'sql',
        '.sh': 'bash',
        '.yml': 'yaml',
        '.yaml': 'yaml',
        '.xml': 'xml',
        '.java': 'java',
        '.cpp': 'cpp',
        '.c': 'c',
        '.go': 'go',
        '.rs': 'rust',
        '.rb': 'ruby',
        '.php': 'php'
    }
    
    return type_map.get(ext, 'text')


def count_lines_of_code(code: str) -> Dict[str, int]:
    """
    Count lines of code statistics
    
    Args:
        code: Source code string
        
    Returns:
        Dict with total, code, comments, and blank line counts
    """
    lines = code.split('\n')
    
    total = len(lines)
    blank = sum(1 for line in lines if not line.strip())
    comments = sum(1 for line in lines if line.strip().startswith('#'))
    code_lines = total - blank - comments
    
    return {
        'total': total,
        'code': code_lines,
        'comments': comments,
        'blank': blank
    }


def extract_dependencies(code: str, file_type: str) -> List[str]:
    """
    Extract dependencies from code
    
    Args:
        code: Source code
        file_type: Type of file (python, javascript, etc.)
        
    Returns:
        List of dependency names
    """
    dependencies = []
    
    if file_type == 'python':
        # Extract from import statements
        import_pattern = r'^(?:from|import)\s+([a-zA-Z0-9_]+)'
        matches = re.findall(import_pattern, code, re.MULTILINE)
        dependencies.extend(matches)
    
    elif file_type == 'javascript' or file_type == 'typescript':
        # Extract from require/import
        require_pattern = r'require\([\'"]([^\'\"]+)[\'"]\)'
        import_pattern = r'from\s+[\'"]([^\'\"]+)[\'"]'
        
        dependencies.extend(re.findall(require_pattern, code))
        dependencies.extend(re.findall(import_pattern, code))
    
    # Remove duplicates and built-in modules
    dependencies = list(set(dependencies))
    
    # Filter out relative imports and built-in modules
    builtin_modules = {
        'os', 'sys', 'json', 'time', 'datetime', 'math', 'random',
        're', 'pathlib', 'typing', 'collections', 'itertools'
    }
    
    dependencies = [
        dep for dep in dependencies
        if not dep.startswith('.') and dep not in builtin_modules
    ]
    
    return dependencies


def generate_requirements_txt(dependencies: List[str]) -> str:
    """
    Generate requirements.txt content from dependencies
    
    Args:
        dependencies: List of package names
        
    Returns:
        requirements.txt content
    """
    # Common package versions (can be updated)
    version_map = {
        'fastapi': '0.115.6',
        'uvicorn': '0.30.6',
        'pydantic': '2.9.2',
        'sqlalchemy': '2.0.35',
        'requests': '2.31.0',
        'pandas': '2.2.0',
        'numpy': '1.26.4',
        'flask': '3.0.2',
        'django': '5.0.2',
        'pytest': '8.0.0'
    }
    
    lines = []
    for dep in sorted(set(dependencies)):
        version = version_map.get(dep.lower(), '')
        if version:
            lines.append(f"{dep}=={version}")
        else:
            lines.append(dep)
    
    return '\n'.join(lines)


def parse_tech_stack(tech_stack: List[str]) -> Dict[str, List[str]]:
    """
    Categorize tech stack components
    
    Args:
        tech_stack: List of technologies
        
    Returns:
        Dict with categorized technologies
    """
    categories = {
        'backend': [],
        'frontend': [],
        'database': [],
        'tools': []
    }
    
    backend_tech = {
        'fastapi', 'flask', 'django', 'express', 'nodejs',
        'python', 'javascript', 'typescript', 'java', 'go'
    }
    
    frontend_tech = {
        'react', 'vue', 'angular', 'svelte', 'html', 'css',
        'tailwind', 'bootstrap', 'nextjs'
    }
    
    database_tech = {
        'postgresql', 'mysql', 'mongodb', 'sqlite', 'redis',
        'elasticsearch', 'dynamodb'
    }
    
    for tech in tech_stack:
        tech_lower = tech.lower()
        
        if tech_lower in backend_tech:
            categories['backend'].append(tech)
        elif tech_lower in frontend_tech:
            categories['frontend'].append(tech)
        elif tech_lower in database_tech:
            categories['database'].append(tech)
        else:
            categories['tools'].append(tech)
    
    return categories


def validate_code_syntax(code: str, file_type: str) -> Dict[str, Any]:
    """
    Validate code syntax
    
    Args:
        code: Source code
        file_type: Type of file
        
    Returns:
        Dict with validation results
    """
    result = {
        'valid': True,
        'errors': [],
        'warnings': []
    }
    
    if file_type == 'python':
        try:
            compile(code, '<string>', 'exec')
        except SyntaxError as e:
            result['valid'] = False
            result['errors'].append({
                'line': e.lineno,
                'message': str(e.msg),
                'type': 'SyntaxError'
            })
    
    return result


def format_file_size(size_bytes: int) -> str:
    """
    Format file size in human-readable format
    
    Args:
        size_bytes: Size in bytes
        
    Returns:
        Formatted size string
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    
    return f"{size_bytes:.1f} TB"


def get_project_stats(project_path: str) -> Dict[str, Any]:
    """
    Get statistics about a project
    
    Args:
        project_path: Path to project directory
        
    Returns:
        Dict with project statistics
    """
    project_root = Path(project_path)
    
    if not project_root.exists():
        return {}
    
    stats = {
        'total_files': 0,
        'total_size': 0,
        'file_types': {},
        'total_lines': 0
    }
    
    for file_path in project_root.rglob('*'):
        if file_path.is_file():
            stats['total_files'] += 1
            stats['total_size'] += file_path.stat().st_size
            
            # Count by type
            file_type = detect_file_type(file_path.name)
            stats['file_types'][file_type] = stats['file_types'].get(file_type, 0) + 1
            
            # Count lines for text files
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    stats['total_lines'] += sum(1 for _ in f)
            except:
                pass
    
    stats['total_size_formatted'] = format_file_size(stats['total_size'])
    
    return stats
