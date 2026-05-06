#!/usr/bin/env python3
"""
Semgrep集成工具：静态代码分析

This module provides integration with Semgrep for:
1. Rule management
2. Code scanning
3. Result parsing
4. Custom rule generation
"""

import os
import subprocess
import json
import logging
from typing import List, Dict, Optional

logger = logging.getLogger(__name__)

class SemgrepIntegration:
    """Semgrep integration wrapper"""
    
    def __init__(self, semgrep_path: str = "semgrep"):
        self.semgrep_path = semgrep_path
        self.rule_sets = {
            "security": "p/security-code-scan",
            "owasp-top-10": "p/owasp-top-10",
            "cwe-top-25": "p/cwe-top-25",
            "python": "p/python"
        }
        logger.info("SemgrepIntegration initialized")
    
    def run_scan(self, target_path: str, rule_set: str = "security") -> List[Dict]:
        """Run Semgrep scan on target directory"""
        logger.info(f"Running Semgrep scan on {target_path}")
        
        rules = self.rule_sets.get(rule_set, rule_set)
        
        try:
            # Run Semgrep
            result = subprocess.run(
                [self.semgrep_path, "scan", target_path, "--config", rules, "--format=json"],
                check=True,
                capture_output=True,
                text=True
            )
            
            # Parse results
            results = json.loads(result.stdout)
            
            # Process findings
            findings = results.get("results", [])
            parsed_findings = self.parse_findings(findings)
            
            logger.info(f"Semgrep scan completed, found {len(parsed_findings)} findings")
            return parsed_findings
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error running Semgrep scan: {e.stderr}")
            return []
        except json.JSONDecodeError as e:
            logger.error(f"Error parsing Semgrep results: {str(e)}")
            return []
    
    def parse_findings(self, findings: List[Dict]) -> List[Dict]:
        """Parse Semgrep findings into standardized format"""
        parsed = []
        
        for finding in findings:
            check_id = finding.get("check_id", "")
            path = finding.get("path", "")
            start_line = finding.get("start", {}).get("line", 0)
            message = finding.get("message", "")
            severity = finding.get("severity", "WARNING")
            
            # Map Semgrep severity to standard levels
            severity_map = {
                "ERROR": "high",
                "WARNING": "medium",
                "INFO": "low"
            }
            
            parsed.append({
                "tool": "Semgrep",
                "type": check_id.split(".")[-1],
                "severity": severity_map.get(severity, "medium"),
                "location": f"{path}:{start_line}",
                "description": message
            })
        
        return parsed
    
    def create_custom_rule(self, rule_name: str, pattern: str, message: str) -> bool:
        """Create custom Semgrep rule"""
        logger.info(f"Creating custom Semgrep rule: {rule_name}")
        
        rule = {
            "rules": [
                {
                    "id": f"custom/{rule_name}",
                    "pattern": pattern,
                    "message": message,
                    "severity": "ERROR",
                    "languages": ["python"]
                }
            ]
        }
        
        try:
            with open(f"{rule_name}.yaml", "w") as f:
                import yaml
                yaml.dump(rule, f)
            
            logger.info(f"Custom rule created: {rule_name}.yaml")
            return True
            
        except Exception as e:
            logger.error(f"Error creating custom rule: {str(e)}")
            return False
    
    def scan_with_custom_rules(self, target_path: str, rule_file: str) -> List[Dict]:
        """Run scan with custom rules"""
        logger.info(f"Running Semgrep scan with custom rules: {rule_file}")
        
        try:
            # Run Semgrep with custom rules
            result = subprocess.run(
                [self.semgrep_path, "scan", target_path, "--config", rule_file, "--format=json"],
                check=True,
                capture_output=True,
                text=True
            )
            
            # Parse results
            results = json.loads(result.stdout)
            findings = results.get("results", [])
            
            return self.parse_findings(findings)
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error running custom Semgrep scan: {e.stderr}")
            return []
