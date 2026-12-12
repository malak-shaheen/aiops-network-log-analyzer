from typing import List, Literal
from pydantic import BaseModel, Field
class IncidentAnalysis(BaseModel):
    device_hostname: str = Field(
        description="Hostname of the affected Huawei device (e.g., R2, SW1)"
    )
    severity: Literal["Low", "Medium", "High", "Critical"] = Field(
        description="Severity level of the network incident"
    )
    affected_component: str = Field(
        description="Affected protocol, interface, or feature (e.g., OSPF, NAT/ACL, VLAN Trunk)"
    )
    root_cause: str = Field(
        description="Clear technical explanation of why the incident occurred"
    )
    remediation_commands: List[str] = Field(
        description="Exact Huawei VRP CLI commands to fix the issue"
    )
    verification_commands: List[str] = Field(
        description="Huawei VRP display or ping commands to verify the fix"
    )