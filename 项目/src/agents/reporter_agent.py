#!/usr/bin/env python3
"""
报告Agent：生成合规文档与修复建议

This Agent is responsible for:
1. Generating compliance reports
2. Mapping results to regulatory standards
3. Providing remediation recommendations
4. Visualizing compliance status
"""

import asyncio
import logging
from datetime import datetime
from typing import List, Dict, Optional
from pydantic import BaseModel

logger = logging.getLogger(__name__)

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
    generated_at: datetime
    compliance_standards: List[str]

class ReporterAgent:
    """Main reporter Agent for compliance documentation"""
    
    def __init__(self):
        self.reports: Dict[str, ComplianceReport] = {}
        self.compliance_mapping = {
            "等保2.0": ["物理安全", "网络安全", "主机安全", "应用安全", "数据安全"],
            "PCI DSS": ["网络安全", "加密", "访问控制", "监控", "漏洞管理"]
        }
        logger.info("ReporterAgent initialized")
    
    def is_alive(self) -> bool:
        """Check if agent is alive"""
        return True
    
    async def generate_report(
        self,
        scan_results: List[ScanResult],
        compliance_standards: List[str]
    ) -> ComplianceReport:
        """Generate comprehensive compliance report"""
        logger.info("Generating compliance report")
        
        # Calculate metrics
        total_repos = len(scan_results)
        total_vulnerabilities = sum(len(result.vulnerabilities) for result in scan_results)
        
        high_risk_count = 0
        medium_risk_count = 0
        low_risk_count = 0
        
        for result in scan_results:
            for vuln in result.vulnerabilities:
                risk_level = vuln.get("risk_level", "medium").lower()
                if risk_level in ["critical", "high"]:
                    high_risk_count += 1
                elif risk_level == "medium":
                    medium_risk_count += 1
                else:
                    low_risk_count += 1
        
        # Calculate compliance score
        compliance_score = self._calculate_compliance_score(
            total_vulnerabilities, high_risk_count, medium_risk_count
        )
        
        # Generate recommendations
        recommendations = await self._generate_recommendations(
            scan_results, compliance_standards
        )
        
        # Create report
        report_id = f"report_{int(datetime.now().timestamp())}"
        report = ComplianceReport(
            report_id=report_id,
            total_repos=total_repos,
            total_vulnerabilities=total_vulnerabilities,
            high_risk_count=high_risk_count,
            medium_risk_count=medium_risk_count,
            low_risk_count=low_risk_count,
            compliance_score=compliance_score,
            recommendations=recommendations,
            generated_at=datetime.now(),
            compliance_standards=compliance_standards
        )
        
        self.reports[report_id] = report
        logger.info(f"Report {report_id} generated successfully")
        
        return report
    
    async def get_report(self, report_id: str) -> Optional[ComplianceReport]:
        """Get report by ID"""
        return self.reports.get(report_id)
    
    def _calculate_compliance_score(
        self,
        total_vulnerabilities: int,
        high_risk_count: int,
        medium_risk_count: int
    ) -> float:
        """Calculate compliance score based on vulnerabilities"""
        # Score calculation formula
        penalty = high_risk_count * 10 + medium_risk_count * 5
        base_score = 100 - penalty
        
        # Ensure score is between 0 and 100
        return max(0, min(100, base_score))
    
    async def _generate_recommendations(
        self,
        scan_results: List[ScanResult],
        compliance_standards: List[str]
    ) -> List[str]:
        """Generate remediation recommendations"""
        recommendations = []
        
        for standard in compliance_standards:
            if standard == "等保2.0":
                recommendations.extend(self._generate_grade_protection_recommendations(scan_results))
            elif standard == "PCI DSS":
                recommendations.extend(self._generate_pci_dss_recommendations(scan_results))
        
        return recommendations
    
    def _generate_grade_protection_recommendations(self, scan_results: List[ScanResult]) -> List[str]:
        """Generate recommendations for 等保2.0"""
        recs = []
        
        for result in scan_results:
            for vuln in result.vulnerabilities:
                if vuln["type"] == "SQL Injection":
                    recs.append("等保2.0-应用安全: 实现输入验证与参数化查询，防止SQL注入")
                elif vuln["type"] == "XSS Vulnerability":
                    recs.append("等保2.0-应用安全: 实施输出编码，防止跨站脚本攻击")
                elif vuln["type"] == "Hardcoded Secret":
                    recs.append("等保2.0-数据安全: 使用密钥管理系统存储敏感信息，避免硬编码")
        
        return recs
    
    def _generate_pci_dss_recommendations(self, scan_results: List[ScanResult]) -> List[str]:
        """Generate recommendations for PCI DSS"""
        recs = []
        
        for result in scan_results:
            for vuln in result.vulnerabilities:
                if "credit_card" in vuln.get("description", "").lower():
                    recs.append("PCI DSS-加密: 对信用卡数据进行端到端加密传输与存储")
                elif "access" in vuln.get("description", "").lower():
                    recs.append("PCI DSS-访问控制: 实施最小权限原则，限制敏感数据访问")
        
        return recs
    
    async def export_report(self, report_id: str, format: str = "pdf") -> str:
        """Export report to specified format"""
        logger.info(f"Exporting report {report_id} to {format}")
        
        if report_id not in self.reports:
            raise ValueError(f"Report {report_id} not found")
        
        # Mock export
        return f"Report exported successfully to report_{report_id}.{format}"
