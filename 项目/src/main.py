#!/usr/bin/env python3
"""
金融行业安全合规治理Agent主入口

This is the main entry point for the financial industry security compliance governance Agent.
It orchestrates the multi-Agent workflow and provides API endpoints for integration.
"""

import asyncio
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("compliance_agent.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Import Agents
from src.agents.scheduler_agent import SchedulerAgent
from src.agents.scanner_agent import ScannerAgent
from src.agents.validator_agent import ValidatorAgent
from src.agents.reporter_agent import ReporterAgent

# Global Agents
scheduler_agent: Optional[SchedulerAgent] = None
scanner_agent: Optional[ScannerAgent] = None
validator_agent: Optional[ValidatorAgent] = None
reporter_agent: Optional[ReporterAgent] = None

class TaskRequest(BaseModel):
    """Task request model for compliance scanning"""
    repo_urls: List[str]
    cloud_resources: List[str]
    compliance_standards: List[str] = ["等保2.0", "PCI DSS"]
    scan_depth: str = "full"

class ScanResult(BaseModel):
    """Model for scan results"""
    repo_name: str
    vulnerabilities: List[Dict]
    compliance_issues: List[Dict]
    scan_time: float

class ComplianceReport(BaseModel):
    """Model for compliance reports"""
    report_id: str
    total_repos: int
    total_vulnerabilities: int
    high_risk_count: int
    medium_risk_count: int
    low_risk_count: int
    compliance_score: float
    recommendations: List[str]

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    global scheduler_agent, scanner_agent, validator_agent, reporter_agent
    
    # Initialize Agents
    logger.info("Initializing Compliance Agents...")
    scheduler_agent = SchedulerAgent()
    scanner_agent = ScannerAgent()
    validator_agent = ValidatorAgent()
    reporter_agent = ReporterAgent()
    
    logger.info("Agents initialized successfully")
    yield
    
    # Cleanup
    logger.info("Shutting down Compliance Agents...")

app = FastAPI(
    title="金融行业安全合规治理Agent",
    description="基于GPT-4o的自动化安全合规审计平台",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "金融行业安全合规治理Agent",
        "status": "running",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

@app.post("/api/v1/scan", response_model=ComplianceReport)
async def run_compliance_scan(task: TaskRequest):
    """Run compliance scan on specified repositories and cloud resources"""
    try:
        logger.info(f"Starting compliance scan for {len(task.repo_urls)} repositories")
        
        # Step 1: Schedule task
        schedule_result = await scheduler_agent.schedule_task(
            repo_urls=task.repo_urls,
            cloud_resources=task.cloud_resources,
            compliance_standards=task.compliance_standards
        )
        
        # Step 2: Run scan
        scan_results = await scanner_agent.run_scan(
            task=schedule_result,
            scan_depth=task.scan_depth
        )
        
        # Step 3: Validate vulnerabilities
        validated_results = await validator_agent.validate_vulnerabilities(
            scan_results=scan_results
        )
        
        # Step 4: Generate report
        report = await reporter_agent.generate_report(
            scan_results=validated_results,
            compliance_standards=task.compliance_standards
        )
        
        logger.info("Compliance scan completed successfully")
        return report
        
    except Exception as e:
        logger.error(f"Error running compliance scan: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/reports/{report_id}")
async def get_report(report_id: str):
    """Get compliance report by ID"""
    try:
        report = await reporter_agent.get_report(report_id)
        return report
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Report not found: {str(e)}")

@app.get("/api/v1/agents/status")
async def get_agents_status():
    """Get status of all Agents"""
    status = {
        "scheduler_agent": scheduler_agent.is_alive() if scheduler_agent else False,
        "scanner_agent": scanner_agent.is_alive() if scanner_agent else False,
        "validator_agent": validator_agent.is_alive() if validator_agent else False,
        "reporter_agent": reporter_agent.is_alive() if reporter_agent else False
    }
    return status

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
