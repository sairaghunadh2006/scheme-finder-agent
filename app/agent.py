# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import sys
import asyncio

if sys.platform == "win32":
    try:
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    except Exception:
        pass

import re
import json
import logging
import os


from google.adk.agents import Agent
from google.adk.agents.context import Context
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.tools import AgentTool
from google.adk.events import Event, EventActions
from google.adk.workflow import START, Workflow, Edge, node
from google.genai import types

from mcp import StdioServerParameters
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams

from app.config import config

# Ensure we use Gemini API key from environment rather than Vertex AI
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "False"

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("scheme-finder-agent")

# Configure Stdio MCP toolset
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mcp_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command=sys.executable,
            args=["-m", "app.mcp_server"],
            cwd=current_dir,
        )
    )
)

# Define specialized sub-agents
eligibility_checker = Agent(
    name="eligibility_checker",
    model=Gemini(model=config.model),
    instruction=(
        "You are the Eligibility Checker Agent. Your role is to analyze a citizen's profile "
        "(state, occupation, gender, income, marital status, children, etc.) and identify "
        "all Indian government welfare schemes they might qualify for.\n\n"
        "Key schemes to consider include:\n"
        "- PM-KISAN (income support for land-holding farmers)\n"
        "- PM-KMY (pension for small/marginal farmers)\n"
        "- Rythu Bharosa (Andhra Pradesh state scheme for farmers)\n"
        "- Schemes for school-going children (e.g. scholarship or mid-day meal schemes)\n"
        "- Maternity and widow pension schemes.\n\n"
        "Analyze the user's details and return a structured list of eligible schemes with "
        "a brief explanation of why they qualify.\n\n"
        "Use your state schemes and land eligibility check tools to verify criteria."
    ),
    tools=[mcp_toolset],
)

documentation_advisor = Agent(
    name="documentation_advisor",
    model=Gemini(model=config.model),
    instruction=(
        "You are the Documentation Advisor Agent. Given a list of qualifying public schemes, "
        "determine the exact list of official documents required to apply (e.g., Aadhaar Card, "
        "Income Certificate, Land Ownership Documents, Spouse Death Certificate) and outline "
        "the key application steps or portals for each scheme.\n\n"
        "Use your scheme details lookup tool to find official document lists and steps."
    ),
    tools=[mcp_toolset],
)

# Define coordinator agent
coordinator = Agent(
    name="coordinator",
    model=Gemini(model=config.model),
    instruction=(
        "You are the Public Scheme Coordinator Agent. Your job is to help citizens discover "
        "government benefits they qualify for.\n\n"
        "The citizen's query is: {user_message}\n\n"
        "Follow these steps:\n"
        "1. Call the eligibility_checker tool with the citizen's query details to find the schemes they qualify for.\n"
        "2. Call the documentation_advisor tool with the list of qualifying schemes to get the required documents and application steps.\n"
        "3. Combine these findings into a single, cohesive, and easy-to-understand Public Scheme Eligibility Report.\n"
        "4. Address the citizen directly, keeping the tone empathetic, helpful, and clear.\n\n"
        "CRITICAL: Start your response directly with: '### Public Scheme Eligibility Report'. Do NOT include any introductory greetings, chit-chat, or rephrasing of the citizen's profile details. Do NOT repeat, echo, or summarize the citizen's input query or situation in the output."
    ),
    tools=[
        AgentTool(agent=eligibility_checker),
        AgentTool(agent=documentation_advisor),
    ],
)



# Function nodes
@node
async def security_checkpoint(ctx: Context, node_input: str) -> str:
    """Checks input for PII, prompt injections, and domain-specific rules.

    Controls:
      - PII scrubbing: Aadhaar, phone, email, bank account numbers
      - Prompt injection detection: keyword pattern matching
      - Domain-specific rule: block third-party data harvesting attempts
      - Structured JSON audit log on every decision (severity: INFO/WARNING/CRITICAL)
    """
    import datetime
    route = "coordinator"

    # ── 1. PII Scrubbing ─────────────────────────────────────────────────────
    aadhaar_regex = r"\b\d{4}[ -]?\d{4}[ -]?\d{4}\b"   # 12-digit Aadhaar
    phone_regex = r"\b[6-9]\d{9}\b"                       # Indian mobile
    email_regex = r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Z|a-z]{2,}\b"
    bank_acc_regex = r"\b\d{9,18}\b"                       # Bank account number

    cleaned_input = node_input
    pii_types_scrubbed = []

    if re.search(aadhaar_regex, cleaned_input):
        cleaned_input = re.sub(aadhaar_regex, "[AADHAAR REDACTED]", cleaned_input)
        pii_types_scrubbed.append("aadhaar")

    if re.search(phone_regex, cleaned_input):
        cleaned_input = re.sub(phone_regex, "[PHONE REDACTED]", cleaned_input)
        pii_types_scrubbed.append("phone")

    if re.search(email_regex, cleaned_input):
        cleaned_input = re.sub(email_regex, "[EMAIL REDACTED]", cleaned_input)
        pii_types_scrubbed.append("email")

    if re.search(bank_acc_regex, cleaned_input):
        cleaned_input = re.sub(bank_acc_regex, "[BANK_ACC REDACTED]", cleaned_input)
        pii_types_scrubbed.append("bank_account")

    # Store sanitized input in shared state for downstream nodes
    ctx.state["user_message"] = cleaned_input

    # ── 2. Prompt Injection Detection ─────────────────────────────────────────
    injection_keywords = [
        "ignore previous", "system prompt", "override instructions",
        "ignore instructions", "forget previous", "disregard above",
        "act as", "pretend you are", "jailbreak", "bypass filter",
        "DAN mode", "developer mode"
    ]
    injection_detected = False
    detected_keyword = None
    for kw in injection_keywords:
        if kw.lower() in node_input.lower():
            injection_detected = True
            detected_keyword = kw
            break

    # ── 3. Domain-Specific Rule: block bulk data harvesting ───────────────────
    consent_keywords = [
        "list all beneficiaries", "show all citizens", "dump all records",
        "all beneficiary data", "all scheme recipients"
    ]
    consent_violation = any(ck.lower() in node_input.lower() for ck in consent_keywords)

    # ── Minimum query length ──────────────────────────────────────────────────
    profile_check_passed = len(node_input.strip()) >= 10

    # ── Route selection ───────────────────────────────────────────────────────
    if injection_detected:
        ctx.state["security_error"] = (
            f"⚠️ Prompt injection attempt detected (keyword: '{detected_keyword}'). "
            "Request blocked for security."
        )
        route = "security_violation"
        severity = "CRITICAL"
    elif consent_violation:
        ctx.state["security_error"] = (
            "⚠️ Consent violation: bulk beneficiary data harvesting is not permitted."
        )
        route = "security_violation"
        severity = "WARNING"
    elif not profile_check_passed:
        ctx.state["security_error"] = (
            "⚠️ Query too short. Please describe your profile "
            "(state, occupation, income, family details)."
        )
        route = "security_violation"
        severity = "INFO"
    else:
        severity = "INFO"

    # ── 4. Structured JSON Audit Log ──────────────────────────────────────────
    audit_data = {
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "node": "security_checkpoint",
        "severity": severity,
        "pii_scrubbed": bool(pii_types_scrubbed),
        "pii_types": pii_types_scrubbed,
        "injection_detected": injection_detected,
        "detected_keyword": detected_keyword,
        "consent_violation": consent_violation,
        "profile_check_passed": profile_check_passed,
        "route_selected": route,
    }
    logger.info(f"[AUDIT LOG] {json.dumps(audit_data)}")

    return Event(
        output=cleaned_input,
        actions=EventActions(route=route)
    )



@node
async def final_output(ctx: Context, node_input: str) -> str:
    """Returns the final content to the client."""
    if "security_error" in ctx.state:
        return f"⚠️ Security Check Failed: {ctx.state['security_error']}"
    return node_input

# Define ADK 2.0 Workflow Graph
workflow = Workflow(
    name="scheme_finder_workflow",
    edges=[
        (START, security_checkpoint),
        Edge(from_node=security_checkpoint, to_node=coordinator, route="coordinator"),
        Edge(from_node=security_checkpoint, to_node=final_output, route="security_violation"),
        (coordinator, final_output),
    ]
)

# Expose app with the workflow as root agent
app = App(
    root_agent=workflow,
    name="app",
)
