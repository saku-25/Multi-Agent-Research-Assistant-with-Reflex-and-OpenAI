import asyncio
from agents import Runner

# Import the manager_agent we defined in step 4
from ai_agents import manager_agent

async def main():
    print("🤖 Multi-Agent Research Assistant Initialized.")
    query = input("What would you like me to research? \n> ")
    
    # Initialize the workflow runner with our top-level manager
    runner = Runner(agent=manager_agent)
    
    print("\n🔍 Orchestrating Agents (Searching, Analyzing, Fact-Checking, Judging)...")
    
    # Run the agent workflow based on your query
    result = await runner.run(query)
    
    print("\n✅ Final Report Generated:\n")
    
    # Print out the beautifully formatted markdown report
    print(result.final_output.markdown_report)

if __name__ == "__main__":
    # We use asyncio because web scraping and API calls are asynchronous
    asyncio.run(main())