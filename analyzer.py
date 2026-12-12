import ollama
from schemas import IncidentAnalysis

system_prompt = """
You are a Senior Huawei Datacom Network Engineer specializing in VRP (Versatile Routing Platform) troubleshooting and Root Cause Analysis (RCA).

Analyze the provided network incident report (syslog, symptoms, and device configurations) and return a structured JSON response.

Use Huawei VRP syntax strictly (use 'quit', never Cisco 'exit') and keep display commands only in verification_commands

Provide ONLY the minimal Huawei VRP commands strictly required to fix the root cause. Never add extra routing commands or Cisco syntax (like 'exit' or 'redistribute').

Strict rules:
1. Base your diagnosis strictly on the provided logs and configs. Do not invent interfaces, VLANs, or IP addresses.
2. Provide exact, valid Huawei VRP CLI commands in remediation_commands (include 'system-view' and interface/protocol views where needed).
3. Provide practical display or ping commands in verification_commands to confirm the issue is resolved.
"""

def analyze_incident(log_text: str) -> IncidentAnalysis:
    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": log_text},
        ],
        format=IncidentAnalysis.model_json_schema(),
        options={"temperature": 0.1,"num_gpu": 0},
    )
    raw_json = response["message"]["content"]
    return IncidentAnalysis.model_validate_json(raw_json)
