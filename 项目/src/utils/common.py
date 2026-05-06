#!/usr/bin/env python3
"""
通用工具函数

This module contains common utility functions used across the project.
"""

import os
import re
import json
import time
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)

def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email) is not None

def validate_url(url: str) -> bool:
    """Validate URL format"""
    pattern = r'^https?://(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&/=]*)$'
    return re.match(pattern, url) is not None

def sanitize_filename(filename: str) -> str:
    """Sanitize filename by removing invalid characters"""
    invalid_chars = r'[<>:"/\\|?*]'
    return re.sub(invalid_chars, '', filename)

def read_file(file_path: str) -> Optional[str]:
    """Read file content"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        logger.error(f"Error reading file {file_path}: {str(e)}")
        return None

def write_file(file_path: str, content: str) -> bool:
    """Write content to file"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception as e:
        logger.error(f"Error writing file {file_path}: {str(e)}")
        return False

def json_to_dict(json_str: str) -> Optional[Dict]:
    """Convert JSON string to dictionary"""
    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        logger.error(f"Error parsing JSON: {str(e)}")
        return None

def dict_to_json(data: Dict) -> str:
    """Convert dictionary to JSON string"""
    return json.dumps(data, indent=2, ensure_ascii=False)

def get_file_size(file_path: str) -> int:
    """Get file size in bytes"""
    try:
        return os.path.getsize(file_path)
    except Exception as e:
        logger.error(f"Error getting file size {file_path}: {str(e)}")
        return 0

def get_file_extension(file_path: str) -> str:
    """Get file extension"""
    return os.path.splitext(file_path)[1].lower()

def is_python_file(file_path: str) -> bool:
    """Check if file is a Python file"""
    return get_file_extension(file_path) in ['.py', '.pyc', '.pyo']

def is_javascript_file(file_path: str) -> bool:
    """Check if file is a JavaScript file"""
    return get_file_extension(file_path) in ['.js', '.jsx', '.ts', '.tsx']

def is_config_file(file_path: str) -> bool:
    """Check if file is a configuration file"""
    return get_file_extension(file_path) in ['.json', '.yaml', '.yml', '.ini', '.env']

def get_current_timestamp() -> int:
    """Get current Unix timestamp"""
    return int(time.time())

def get_current_datetime() -> str:
    """Get current datetime as string"""
    return datetime.now().isoformat()

def format_datetime(dt: datetime) -> str:
    """Format datetime as string"""
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def calculate_hash(data: str) -> str:
    """Calculate SHA-256 hash of data"""
    import hashlib
    return hashlib.sha256(data.encode()).hexdigest()

def truncate_string(s: str, max_length: int = 100) -> str:
    """Truncate string to max length with ellipsis"""
    if len(s) <= max_length:
        return s
    return s[:max_length] + "..."

def extract_github_urls(text: str) -> List[str]:
    """Extract GitHub repository URLs from text"""
    pattern = r'https?://github\.com/[a-zA-Z0-9-]+/[a-zA-Z0-9-]+(?:\.git)?'
    return re.findall(pattern, text)

def extract_api_keys(text: str) -> List[str]:
    """Extract potential API keys from text"""
    patterns = [
        r'api[_\-]key\s*=\s*["\']([a-zA-Z0-9]+)["\']',
        r'secret[_\-]key\s*=\s*["\']([a-zA-Z0-9]+)["\']',
        r'token\s*=\s*["\']([a-zA-Z0-9]+)["\']'
    ]
    
    keys = []
    for pattern in patterns:
        matches = re.findall(pattern, text)
        keys.extend(matches)
    
    return keys

def chunk_list(lst: List, chunk_size: int) -> List[List]:
    """Split list into chunks of specified size"""
    return [lst[i:i+chunk_size] for i in range(0, len(lst), chunk_size)]

def retry(func, max_retries: int = 3, delay: float = 1.0) -> Any:
    """Retry function with exponential backoff"""
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            logger.warning(f"Attempt {attempt + 1} failed: {str(e)}")
            if attempt < max_retries - 1:
                time.sleep(delay * (2 ** attempt))
    
    raise Exception(f"All {max_retries} attempts failed")

def safe_divide(a: float, b: float) -> float:
    """Safe division with zero check"""
    if b == 0:
        return 0.0
    return a / b

def percentage(part: float, whole: float) -> float:
    """Calculate percentage"""
    if whole == 0:
        return 0.0
    return (part / whole) * 100

def is_valid_ip(ip: str) -> bool:
    """Validate IP address format"""
    import ipaddress
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False

def is_valid_domain(domain: str) -> bool:
    """Validate domain name format"""
    pattern = r'^[a-zA-Z0-9][a-zA-Z0-9-]{0,61}[a-zA-Z0-9]\.[a-zA-Z]{2,}$'
    return re.match(pattern, domain) is not None

def convert_size(size_bytes: int) -> str:
    """Convert bytes to human readable format"""
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    import math
    i = int(math.floor(math.log(size_bytes, 1024)))
    p = math.pow(1024, i)
    s = round(size_bytes / p, 2)
    
    return f"{s} {size_names[i]}"

def get_environment() -> str:
    """Get current environment"""
    return os.getenv("ENVIRONMENT", "development")

def is_production() -> bool:
    """Check if running in production environment"""
    return get_environment().lower() == "production"

def is_development() -> bool:
    """Check if running in development environment"""
    return get_environment().lower() == "development"

def is_testing() -> bool:
    """Check if running in testing environment"""
    return get_environment().lower() == "testing"

def get_project_root() -> str:
    """Get project root directory"""
    return os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def get_src_directory() -> str:
    """Get src directory"""
    return os.path.join(get_project_root(), "src")

def get_config_directory() -> str:
    """Get config directory"""
    return os.path.join(get_src_directory(), "config")

def get_log_directory() -> str:
    """Get log directory"""
    log_dir = os.path.join(get_project_root(), "logs")
    os.makedirs(log_dir, exist_ok=True)
    return log_dir

def get_temp_directory() -> str:
    """Get temp directory"""
    temp_dir = os.path.join(get_project_root(), "temp")
    os.makedirs(temp_dir, exist_ok=True)
    return temp_dir

def clean_temp_directory() -> None:
    """Clean temp directory"""
    temp_dir = get_temp_directory()
    for file in os.listdir(temp_dir):
        file_path = os.path.join(temp_dir, file)
        try:
            if os.path.isfile(file_path):
                os.unlink(file_path)
            elif os.path.isdir(file_path):
                import shutil
                shutil.rmtree(file_path)
        except Exception as e:
            logger.error(f"Error cleaning temp directory: {str(e)}")

def setup_logging() -> None:
    """Setup logging configuration"""
    import logging
    
    log_level = os.getenv("LOG_LEVEL", "INFO")
    log_file = os.getenv("LOG_FILE", "compliance_agent.log")
    
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(os.path.join(get_log_directory(), log_file)),
            logging.StreamHandler()
        ]
    )

def get_git_revision() -> str:
    """Get current git revision"""
    try:
        import subprocess
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True,
            text=True
        )
        return result.stdout.strip()
    except Exception as e:
        logger.error(f"Error getting git revision: {str(e)}")
        return "unknown"

def get_python_version() -> str:
    """Get Python version"""
    import sys
    return f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"

def get_system_info() -> Dict:
    """Get system information"""
    import platform
    
    return {
        "os": platform.system(),
        "os_version": platform.release(),
        "python_version": get_python_version(),
        "architecture": platform.machine(),
        "processor": platform.processor(),
        "git_revision": get_git_revision()
    }

def print_system_info() -> None:
    """Print system information"""
    info = get_system_info()
    print("System Information:")
    print(f"OS: {info['os']} {info['os_version']}")
    print(f"Python: {info['python_version']}")
    print(f"Architecture: {info['architecture']}")
    print(f"Processor: {info['processor']}")
    print(f"Git Revision: {info['git_revision']}")
