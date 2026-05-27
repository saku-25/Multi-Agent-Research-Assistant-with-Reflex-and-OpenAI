# Multi-Agent Research Assistant

## Description
A full-stack, AI-powered research assistant that utilizes a team of specialized autonomous agents to gather, draft, fact-check, and evaluate information on complex topics. Built entirely in Python, this project leverages the **OpenAI Agents SDK** for orchestration, the **Olostep API** for live web scraping, **Pydantic** for structured data validation, and **Reflex** for a sleek, reactive web interface.

Instead of relying on a single language model prompt, this system divides the labor among four distinct AI personas, ensuring the final generated report is accurate, well-cited, and deeply researched.

## Key Features
- **Multi-Agent Architecture**: Collaborative AI workflow featuring Manager, Analyst, Fact-Checker, and Judge agents.
- **Live Web Access**: Bypasses knowledge-cutoff limitations by actively searching and reading live webpages.
- **Automated Fact-Checking**: Dedicated validation loops cross-reference bold claims, statistics, and dates against source data.
- **Quality Assurance**: An AI Judge scores drafts and triggers recursive research if the quality falls below the 85% threshold.
- **Modern Web Interface**: A fully responsive UI built with Reflex, featuring real-time state updates and loading states.

## 🧠 The AI Team (Architecture)
1. **Manager Agent**: The orchestrator. Receives the user's prompt, decides which web tools to call, and delegates tasks using "handoffs" to specialized sub-agents.
2. **Analyst Agent**: The specialist writer. Takes raw, scraped web data and synthesizes it into a beautifully formatted Markdown report.
3. **Fact-Checker Agent**: The skeptic. Reviews the drafted report for verifiable claims (statistics, financial figures) and flags anything lacking concrete evidence.
4. **Judge Agent**: The final sign-off. Scores the report (0.0 to 1.0). If the score drops below 0.85, it forces the Manager to conduct further web research to fill the gaps.

## 🛠️ Tech Stack
- **Backend Framework**: [OpenAI Agents SDK](https://github.com/openai/openai-agents)
- **Web Scraping/Search**: [Olostep API](https://olostep.com/)
- **Data Structuring**: Pydantic
- **Frontend/Web UI**: [Reflex](https://reflex.dev/) (Pure Python React framework)

