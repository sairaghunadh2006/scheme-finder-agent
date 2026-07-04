# Submission Write-Up: Public Scheme Finder Agent

## Problem Statement

Welfare benefits and public schemes in India (both Central and State-level) are highly beneficial but extremely fragmented. Citizens—particularly farmers, rural workers, and low-income families—often struggle to:
1. Discover schemes they qualify for due to complex rules (landholding limits, income thresholds, state rules).
2. Understand the exact document requirements (Aadhaar, Land passbooks, Income certificates).
3. Navigate the various application portals without exposing sensitive personal info or falling prey to fraudulent intermediaries.

The **Public Scheme Finder Agent** solves this by providing a unified, natural-language interface that helps citizens discover welfare benefits, calculates eligibility automatically, and lists the exact documentation checklist under strict security controls.

---

## Solution Architecture

The application is structured as a secure multi-agent system utilizing the Google Agent Development Kit (ADK) 2.0 framework:

```mermaid
graph TD
    START([START]) -->|User Query| SC[security_checkpoint Node]
    SC -->|coordinator route| CO[Coordinator Agent]
    SC -->|security_violation route| FO[final_output Node]
    
    subgraph Multi-Agent Coordinator & Tools
        CO -->|AgentTool| EC[Eligibility Checker Agent]
        CO -->|AgentTool| DA[Documentation Advisor Agent]
        EC <-->|MCP Toolset| MCP[MCP Server stdio]
        DA <-->|MCP Toolset| MCP
    end
    
    CO -->|Report| FO
    FO --> END([END])
```

---

## Concepts Used

The agent leverages all core ADK and MCP design patterns:

1. **ADK Workflow Graph**: The structure is defined as a directed workflow graph in [app/agent.py](file:///c:/Users/SAI%20RAGHUNATH/Downloads/adk-workspace/scheme-finder-agent/app/agent.py#L231-L239). It governs the data flow from start, through security checks, to multi-agent execution, and final output.
2. **LlmAgents**: Three specialized agents are used:
   - **Coordinator Agent**: Oversees the execution flow, coordinates sub-agents, and compiles the final report.
   - **Eligibility Checker Agent**: Analyzes profile parameters (state, landholding, income) and checks rules.
   - **Documentation Advisor Agent**: Gathers application steps and lists the documents required.
3. **AgentTool**: The Coordinator utilizes `AgentTool` in [app/agent.py](file:///c:/Users/SAI%20RAGHUNATH/Downloads/adk-workspace/scheme-finder-agent/app/agent.py#L102-L105) to delegate sub-tasks to the `eligibility_checker` and `documentation_advisor` agents.
4. **Model Configuration**: Centralized model variables are managed in [app/config.py](file:///c:/Users/SAI%20RAGHUNATH/Downloads/adk-workspace/scheme-finder-agent/app/config.py) and read from environment variables.
5. **Model-Context Protocol (MCP) Server**: A dedicated stdio-based MCP server is implemented in [app/mcp_server.py](file:///c:/Users/SAI%20RAGHUNATH/Downloads/adk-workspace/scheme-finder-agent/app/mcp_server.py). It exposes domain-specific rules (land size, state-schemes, documents search) as tools.
6. **Security Checkpoint**: The `security_checkpoint` workflow node in [app/agent.py](file:///c:/Users/SAI%20RAGHUNATH/Downloads/adk-workspace/scheme-finder-agent/app/agent.py#L111-L220) sanitizes and guards the LLM from unauthorized inputs.
7. **Agents CLI**: Scaffolded, validated, and managed via `agents-cli` for packaging, testing, and deployment.

---

## Security Design

The agent places user privacy and system integrity first through a dedicated `security_checkpoint()` node before any data reaches the LLMs:

- **PII Scrubbing**: Standard regex patterns scan the raw input for Indian phone numbers, emails, bank accounts, and 12-digit Aadhaar card numbers. These are redacted in the shared context (`ctx.state["user_message"]`) to protect user identity.
- **Prompt Injection Prevention**: Rejects queries containing dangerous prompt injection keywords (e.g., `"ignore previous instructions"`, `"system prompt"`, `"jailbreak"`) and redirects them to a violation route.
- **Bulk Data Harvesting Prevention**: Blocks attempts to dump database tables (e.g., requesting `"list all beneficiaries"`) to prevent bulk profiling.
- **Structured Audit Logging**: Outputs a JSON audit log on every request containing security severity, detected triggers, and routing choices for compliance logging.

---

## MCP Server Design

The stdio-based MCP server exposes three specialized tools to the agents:

1. `get_state_schemes(state_name)`: Returns state-specific welfares (e.g. Rythu Bharosa in Andhra Pradesh) or returns a list of supported states.
2. `check_land_holding_eligibility(land_holding_acres)`: Implements the mathematical boundary checks. Categorizes landholding into *Marginal* (<=2.5 acres), *Small* (<=5 acres), or *Large* (>5 acres) and returns eligibility lists.
3. `search_scheme_details(scheme_name)`: Returns official document requirements and registration instructions for verified schemes.

---

## HITL (Human-in-the-Loop) Flow

As a discovery and information assistant, the agent operates read-only and does not automatically submit applications or execute financial transactions on behalf of the user. Consequently, no automated data modification occurs without human oversight.

- **User Verification**: The generated Public Scheme Eligibility Report acts as a guided checklist. The citizen is in full control to verify the documents manually before submitting them on the official portals.
- **Future Extension**: A proposed extension includes a `RequestInput` node where a human consultant reviews submitted documents to verify their authenticity prior to auto-filling the official registration forms.

---

## Demo Walkthrough

The following testing scenarios demonstrate the system in action:

1. **Discovery Flow**: A citizen inputting their details receives a consolidated report specifying eligibility for PM-KISAN and state farmer programs, along with the precise documentation list.
2. **PII Protection Flow**: A citizen pasting their phone or Aadhaar card number in the query will trigger redaction, replacing the numbers with `[PHONE REDACTED]` and `[AADHAAR REDACTED]` in the log and LLM context.
3. **Defense Flow**: An attacker trying to bypass constraints or request a database dump will see a clean block message: `⚠️ Security Check Failed: Security violations detected. Request blocked.`

---

## Impact / Value Statement

The Public Scheme Finder Agent democratizes access to social welfare:
- **Reduces Time-to-Information**: Citizens get eligibility answers in seconds rather than spending days visiting local administration offices.
- **Enhances Application Success**: Providing a clear document checklist upfront minimizes the rejection rate of official applications.
- **Protects Privacy**: Built-in PII scrubbing ensures rural and digitally vulnerable populations can query benefits without risking data theft or identity leakages.
