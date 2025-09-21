
"""
Script to duplicate the folder structure of the multimodal-agents-course project.
This script creates the same directory structure and files (as empty files) in a new location.
"""

import os
import shutil
from pathlib import Path
from typing import Dict, List, Set

def create_directory_structure(source_path: str, target_path: str) -> None:
    """
    Create a duplicate directory structure from source to target.
    
    Args:
        source_path: Path to the source directory
        target_path: Path where the duplicate structure will be created
    """
    
    # Define the complete structure based on analysis
    structure = {
        # Root level files
        "files": [
            "GETTING_STARTED.md",
            "LICENSE", 
            "Makefile",
            "README.md",
            "docker-compose.dev.yml",
            "docker-compose.yml",
            ".dockerignore",
            ".gitattributes",
            ".gitignore",
            ".python-version"
        ],
        
        # Directory structure
        "directories": {
            ".git": {},
            ".vscode": {
                "files": ["launch.json", "settings.json"]
            },
            "video-mcp": {
                "files": [
                    "requirements.txt",
                    "poetry.lock", 
                    "pyproject.toml",
                    "uv.lock",
                    ".dockerignore",
                    ".gitignore",
                    ".python-version",
                    "Dockerfile",
                    "Makefile",
                    "README.md"
                ],
                "directories": {
                    ".records": {},
                    "cache_b33d": {},
                    ".venv": {},
                    ".pixeltable": {},
                    "static": {},
                    "notebooks": {},
                    "src": {
                        "directories": {
                            "video_mcp": {}
                        }
                    }
                }
            },
            "video-ui": {
                "files": [
                    "package-lock.json",
                    "tailwind.config.ts",
                    "tsconfig.app.json", 
                    "tsconfig.json",
                    "tsconfig.node.json",
                    "vite.config.ts",
                    "package.json",
                    "postcss.config.js",
                    "bun.lockb",
                    "components.json",
                    "eslint.config.js",
                    "index.html",
                    "nginx.conf",
                    ".dockerignore",
                    ".gitignore",
                    "Dockerfile",
                    "README.md"
                ],
                "directories": {
                    "node_modules": {},
                    "static": {},
                    "public": {},
                    "src": {
                        "files": [
                            "index.css",
                            "main.tsx",
                            "vite-env.d.ts",
                            "App.css",
                            "App.tsx"
                        ],
                        "directories": {
                            "lib": {},
                            "hooks": {},
                            "pages": {},
                            "components": {}
                        }
                    }
                }
            },
            "video-api": {
                "files": [
                    "requirements.txt",
                    "pyproject.toml",
                    "Makefile",
                    "README.md",
                    ".dockerignore",
                    ".python-version",
                    "Dockerfile"
                ],
                "directories": {
                    "shared_media": {},
                    "myenv_kapi": {},
                    "static": {},
                    "notebooks": {},
                    "src": {
                        "directories": {
                            "video_api": {}
                        }
                    }
                }
            },
            "static": {
                "files": [
                    "video_landing_chat.png",
                    "video_ai_diagram.png", 
                    "hal_9000.png"
                ],
                "directories": {
                    "sponsors": {
                        "files": ["opik.png", "pixeltable.png"]
                    },
                    "diagrams": {
                        "files": [
                            "[PartI][MCP]-Architecture.mp4",
                            "[PartII][Agent]-Architecture.mp4"
                        ]
                    }
                }
            },
            "tutorials": {
                "files": ["T1_pixeltable_basics.ipynb"]
            }
        }
    }
    
    def create_structure_recursive(base_path: Path, structure: Dict) -> None:
        """Recursively create directory structure and files."""
        
        # Create files in current directory
        if "files" in structure:
            for file_name in structure["files"]:
                file_path = base_path / file_name
                file_path.parent.mkdir(parents=True, exist_ok=True)
                file_path.touch()
                print(f"Created file: {file_path}")
        
        # Create subdirectories
        if "directories" in structure:
            for dir_name, dir_structure in structure["directories"].items():
                dir_path = base_path / dir_name
                dir_path.mkdir(parents=True, exist_ok=True)
                print(f"Created directory: {dir_path}")
                
                # Recursively create structure in subdirectory
                create_structure_recursive(dir_path, dir_structure)
    
    # Create target directory if it doesn't exist
    target_path = "/Users/tejpalkumawat/Documents/common_repo_genai/Multi_Model_RAG__Chat_with_video__"
    target_dir = Path(target_path)
    target_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Creating duplicate structure in: {target_path}")
    print("=" * 50)
    
    # Create the structure
    create_structure_recursive(target_dir, structure)
    
    print("=" * 50)
    print(f"Successfully created duplicate structure in: {target_path}")
    print(f"Total directories and files created: {count_items(structure)}")

def count_items(structure: Dict) -> int:
    """Count total number of directories and files in the structure."""
    count = 0
    
    # Count files
    if "files" in structure:
        count += len(structure["files"])
    
    # Count directories and their contents recursively
    if "directories" in structure:
        for dir_name, dir_structure in structure["directories"].items():
            count += 1  # Count the directory itself
            count += count_items(dir_structure)
    
    return count

def main():
    """Main function to run the script."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Duplicate the multimodal-agents-course folder structure")
    parser.add_argument("target_path", help="Path where the duplicate structure will be created")
    parser.add_argument("--source", default=".", help="Source path (default: current directory)")
    
    args = parser.parse_args()
    
    # Get absolute paths
    source_path = os.path.abspath(args.source)
    target_path = os.path.abspath(args.target_path)
    
    print(f"Source: {source_path}")
    print(f"Target: {target_path}")
    print()
    
    # Validate source path
    if not os.path.exists(source_path):
        print(f"Error: Source path '{source_path}' does not exist!")
        return 1
    
    # Check if target path already exists
    if os.path.exists(target_path):
        response = input(f"Target path '{target_path}' already exists. Overwrite? (y/N): ")
        if response.lower() != 'y':
            print("Operation cancelled.")
            return 0
        shutil.rmtree(target_path)
    
    try:
        create_directory_structure(source_path, target_path)
        return 0
    except Exception as e:
        print(f"Error creating structure: {e}")
        return 1

if __name__ == "__main__":
    exit(main())
