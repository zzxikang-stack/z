#!/usr/bin/env python3
"""
项目配置文件

This file contains all configuration settings for the compliance Agent.
"""

import os
from dotenv import load_dotenv
from typing import List, Dict, Optional

# Load environment variables
load_dotenv()

class Settings:
    """Application settings"""
    
    # General settings
    PROJECT_NAME: str = "金融行业安全合规治理Agent"
    VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # API settings
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", 8000))
    API_KEY: str = os.getenv("API_KEY", "")
    
    # OpenAI settings
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o")
    MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", 4096))
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", 0.1))
    
    # Security tools
    CODEQL_PATH: str = os.getenv("CODEQL_PATH", "codeql")
    SEMGREP_PATH: str = os.getenv(SEMGREP_PATH, "semgrep")
    
    # Cloud settings
    AWS_ACCESS_KEY_ID: str = os.getenv("AWS_ACCESS_KEY_ID", "")
    AWS_SECRET_ACCESS_KEY: str = os.getenv("AWS_SECRET_ACCESS_KEY", "")
    AZURE_CLIENT_ID: str = os.getenv("AZURE_CLIENT_ID", "")
    AZURE_CLIENT_SECRET: str = os.getenv("AZURE_CLIENT_SECRET", "")
    AZURE_TENANT_ID: str = os.getenv("AZURE_TENANT_ID", "")
    
    # Compliance standards
    COMPLIANCE_STANDARDS: List[str] = ["等保2.0", "PCI DSS", "MITRE ATT&CK"]
    
    # Task settings
    MAX_CONCURRENT_TASKS: int = 3
    SCAN_DEPTH: str = os.getenv("SCAN_DEPTH", "full")
    
    # Database settings
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./compliance.db")
    
    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "compliance_agent.log")
    
    # Integration settings
    DEVSECOPS_PIPELINE_URL: str = os.getenv("DEVSECOPS_PIPELINE_URL", "")
    IM_SYSTEM_WEBHOOK: str = os.getenv("IM_SYSTEM_WEBHOOK", "")
    
    # Performance optimization
    ENABLE_LAYERED_REASONING: bool = True
    LIGHT_MODEL_THRESHOLD: float = 0.8
    
    # Security settings
    SECRET_KEY: str = os.getenv("SECRET_KEY", "")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Compliance rule mapping
    COMPLIANCE_MAPPING: Dict[str, List[str]] = {
        "等保2.0": [
            "物理安全",
            "网络安全", 
            "主机安全",
            "应用安全",
            "数据安全",
            "安全管理"
        ],
        "PCI DSS": [
            "网络安全",
            "加密",
            "访问控制",
            "监控",
            "漏洞管理",
            "安全策略"
        ],
        "MITRE ATT&CK": [
            "初始访问",
            "执行",
            "持久化",
            "权限提升",
            "防御规避",
            "凭证访问",
            "发现",
            "横向移动",
            "收集",
            "命令与控制",
            "渗出",
            "影响"
        ]
    }

settings = Settings()
