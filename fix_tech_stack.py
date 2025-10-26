"""
Fix Tech Stack - Database Migration Script
Fixes existing projects that have tech_stack as list instead of dict
"""
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.connection import SessionLocal
from database.models import Project

print("="*70)
print("  FIXING TECH_STACK IN DATABASE")
print("="*70)
print()

db = SessionLocal()

try:
    # Get all projects
    projects = db.query(Project).all()
    print(f"Found {len(projects)} projects in database")
    print()
    
    fixed_count = 0
    
    for project in projects:
        print(f"Checking Project ID {project.id}: {project.name}")
        
        if project.tech_stack is None:
            print(f"  ℹ️  tech_stack is None - leaving as is")
            continue
        
        # Check if tech_stack is a list
        if isinstance(project.tech_stack, list):
            print(f"  ⚠️  tech_stack is a list: {project.tech_stack}")
            print(f"  🔧 Converting to dict...")
            project.tech_stack = {"technologies": project.tech_stack}
            fixed_count += 1
            print(f"  ✅ Fixed: {project.tech_stack}")
        
        # Check if tech_stack is a string
        elif isinstance(project.tech_stack, str):
            print(f"  ⚠️  tech_stack is a string: {project.tech_stack}")
            print(f"  🔧 Converting to dict...")
            project.tech_stack = {"technologies": [project.tech_stack]}
            fixed_count += 1
            print(f"  ✅ Fixed: {project.tech_stack}")
        
        # If already a dict, it's fine
        elif isinstance(project.tech_stack, dict):
            print(f"  ✅ tech_stack is already a dict")
        
        else:
            print(f"  ⚠️  tech_stack has unknown type: {type(project.tech_stack)}")
            print(f"  🔧 Setting to default dict...")
            project.tech_stack = {"technologies": ["Unknown"]}
            fixed_count += 1
            print(f"  ✅ Fixed: {project.tech_stack}")
        
        print()
    
    # Commit all changes
    if fixed_count > 0:
        print(f"💾 Committing {fixed_count} fixes to database...")
        db.commit()
        print("✅ All fixes committed successfully!")
    else:
        print("✅ No fixes needed - all tech_stack values are already valid!")
    
    print()
    print("="*70)
    print("  MIGRATION COMPLETE")
    print("="*70)
    print()
    print(f"Total projects: {len(projects)}")
    print(f"Fixed projects: {fixed_count}")
    print()

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    db.rollback()

finally:
    db.close()

print("You can now restart your backend!")
print("python run_backend.py")
