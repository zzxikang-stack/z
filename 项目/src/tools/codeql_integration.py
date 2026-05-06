#!/usr/bin/env python3
"""
CodeQL集成工具：静态代码漏洞扫描

This module provides integration with CodeQL for:
1. Database creation
2. Query execution
3. Result parsing
4. Vulnerability reporting
"""

import os
import subprocess
import json
import logging
from typing import List, Dict, Optional

logger = logging.getLogger(__name__)

class CodeQLIntegration:
    """CodeQL integration wrapper"""
    
    def __init__(self, codeql_path: str = "codeql"):
        self.codeql_path = codeql_path
        self.query_suites = {
            "security": "codeql-suites/python-security-extended.qls",
            "quality": "codeql-suites/python-code-scanning.qls",
            "custom": "queries/"
        }
        logger.info("CodeQLIntegration initialized")
    
    def create_database(self, repo_path: str, db_path: str) -> bool:
        """Create CodeQL database for repository"""
        logger.info(f"Creating CodeQL database for {repo_path}")
        
        try:
            # Create database
            subprocess.run(
                [self.codeql_path, "database", "create", db_path, "--language=python", "--source-root", repo_path],
                check=True,
                capture_output=True,
                text=True
            )
            
            logger.info(f"CodeQL database created at {db_path}")
            return True
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error creating CodeQL database: {e.stderr}")
            return False
    
    def run_queries(self, db_path: str, query_suite: str = "security") -> List[Dict]:
        """Run CodeQL queries on database"""
        logger.info(f"Running CodeQL queries on {db_path}")
        
        query_path = self.query_suites.get(query_suite, query_suite)
        
        try:
            # Run queries
            result = subprocess.run(
                [self.codeql_path, "database", "analyze", db_path, query_path, "--format=json", "--output=results.json"],
                check=True,
                capture_output=True,
                text=True
            )
            
            # Parse results
            with open("results.json", "r") as f:
                results = json.load(f)
            
            # Clean up
            os.remove("results.json")
            
            logger.info(f"CodeQL analysis completed, found {len(results)} results")
            return results
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error running CodeQL queries: {e.stderr}")
            return []
    
    def parse_results(self, results: List[Dict]) -> List[Dict]:
        """Parse CodeQL results into standardized format"""
        parsed = []
        
        for result in results:
            rule = result.get("rule", {})
            locations = result.get("locations", [])
            
            for location in locations:
                physical_location = location.get("physicalLocation", {})
                artifact_location = physical_location.get("artifactLocation", {})
                
                parsed.append({
                    "tool": "CodeQL",
                    "type": rule.get("name", "Unknown"),
                    "severity": rule.get("security-severity", "medium"),
                    "location": f"{artifact_location.get('uri', '')}:{physical_location.get('region', {}).get('startLine', 0)}",
                    "description": rule.get("shortDescription", {}).get("text", "No description available")
                })
        
        return parsed
    
    def scan_repository(self, repo_path: str, query_suite: str = "security") -> List[Dict]:
        """Complete repository scan workflow"""
        db_path = f"{repo_path}_codeql_db"
        
        try:
            # Create database
            if not self.create_database(repo_path, db_path):
                return []
            
            # Run queries
            results = self.run_queries(db_path, query_suite)
            
            # Parse results
            parsed_results = self.parse_results(results)
            
            # Clean up database
            import shutil
            shutil.rmtree(db_path)
            
            return parsed_results
            
        except Exception as e:
            logger.error(f"Error scanning repository: {str(e)}")
            return []
