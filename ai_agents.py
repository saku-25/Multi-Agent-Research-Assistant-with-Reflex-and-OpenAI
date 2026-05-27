from agents import Agent
from tools import search_with_scrape
from models import Judgment, MarkdownResearchReport, FactCheckResult

# 1. The Analyst Agent
analyst_agent = Agent(
    name="Analyst",
    instructions="You are an expert technical writer. Take the raw web data provided and write a highly structured, engaging Markdown report. Include citations.",
    output_type=MarkdownResearchReport
)

# 2. The Fact-Checker Agent
fact_checker_agent = Agent(
    name="FactChecker",
    instructions="Review the drafted report. Look for bold claims, statistics, or dates. Cross-reference them with the provided context to ensure accuracy. Flag anything that lacks evidence.",
    output_type=FactCheckResult
)

# 3. The Judge Agent
judge_agent = Agent(
    name="Judge",
    instructions="Review the final report and the FactChecker's notes. Score the report from 0.0 to 1.0. If the score is below 0.85, list exactly what information is missing.",
    output_type=Judgment
)

# 4. The Manager Agent
manager_agent = Agent(
    name="Manager",
    instructions="""You are the lead researcher orchestrating this task. 
    1. Use 'search_with_scrape' to gather data on the user's query.
    2. Pass the data to the Analyst to draft a report.
    3. Pass the draft to the FactChecker.
    4. Pass the draft and fact-check results to the Judge.
    5. If the Judge says 'is_good_enough' is False, use 'search_with_scrape' again to find the missing_information and repeat.""",
    tools=[search_with_scrape],
    handoffs=[analyst_agent, fact_checker_agent, judge_agent]
)