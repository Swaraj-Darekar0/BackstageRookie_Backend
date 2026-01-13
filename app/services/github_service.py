import git
import os
from datetime import datetime
from flask import current_app

class GitHubService:
    def __init__(self):
        # This is no longer used for path generation but may be used elsewhere.
        self.pulled_code_dir = current_app.config.get('PULLED_CODE_DIR')
        
    def clone_repository(self, github_url, destination_path):
        """Clone GitHub repository to a specified destination path."""
        try:
            print(f"Cloning {github_url} to {destination_path}")
            git.Repo.clone_from(github_url, destination_path)
            
            # Log the operation
            self._log_clone_operation(github_url, destination_path)
            
            return destination_path
            
        except Exception as e:
            raise Exception(f"Failed to clone repository: {str(e)}")
    
    def _log_clone_operation(self, github_url, clone_path):
        """Log clone operation for tracking"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'github_url': github_url,
            'local_path': clone_path,
            'status': 'success'
        }
        # You can implement logging to file or database here
        print(f"Repository cloned: {log_entry}")
    
    def get_repository_info(self, repo_path):
        """Extract basic repository information"""
        info = {}
        
        # Read README.md if exists
        readme_path = os.path.join(repo_path, 'README.md')
        if os.path.exists(readme_path):
            with open(readme_path, 'r', encoding='utf-8') as f:
                info['readme'] = f.read()
        
        # Get package files for dependency analysis
        package_files = ['requirements.txt', 'package.json', 'Pipfile', 'pom.xml']
        info['dependencies'] = {}
        
        for file in package_files:
            file_path = os.path.join(repo_path, file)
            if os.path.exists(file_path):
                with open(file_path, 'r', encoding='utf-8') as f:
                    info['dependencies'][file] = f.read()
        
        return info
