import reflex as rx
import asyncio

# The Runner comes from the official library (agents)
from agents import Runner

# But our manager_agent comes from our newly renamed file (ai_agents)
from ai_agents import manager_agent

class State(rx.State):
    """The app state (backend memory) for our Reflex UI."""
    
    # These variables are tracked by the webpage
    query: str = ""
    report: str = ""
    is_processing: bool = False

    # FIX: We manually define the setter function that Reflex failed to auto-generate
    def set_query(self, new_text: str):
        self.query = new_text

    async def run_research(self):
        """This function gets triggered when the user clicks 'Search'."""
        
        # 1. Update the UI to show a loading state
        self.is_processing = True
        self.report = "Gathering data, checking facts, and drafting the report... Please wait."
        yield  # 'yield' tells Reflex to update the webpage immediately

        try:
            # 2. Fire up the multi-agent workflow
            runner = Runner(agent=manager_agent)
            result = await runner.run(self.query)
            
            # 3. Save the final markdown report to be displayed
            self.report = result.final_output.markdown_report
            
        except Exception as e:
            self.report = f"An error occurred during research: {str(e)}"
            
        finally:
            # 4. Turn off the loading state
            self.is_processing = False
            yield  # Update the webpage one last time

def index() -> rx.Component:
    return rx.container(
        rx.vstack(
            rx.heading("Multi-Agent Research Assistant 🤖", size="8"),
            rx.text("Ask a question and watch your AI team gather facts, draft, and verify!"),
            
            # The Search Bar and Button
            rx.hstack(
                rx.input(
                    placeholder="e.g., What are the latest trends in quantum computing?",
                    on_change=State.set_query, # Connects to your State class
                    size="3",
                    width="100%",
                ),
                rx.button(
                    "Start Research",
                    on_click=State.run_research, # Triggers the AI workflow
                    loading=State.is_processing, # Shows a spinner while thinking
                    size="3",
                ),
                width="100%",
                align_items="center",
            ),
            
            rx.divider(margin_y="4"),
            
            # The Output Display Area
            rx.cond(
                State.report != "", # Only show this box if there is a report to display
                rx.box(
                    rx.markdown(State.report),
                    width="100%",
                    padding="2em",
                    border="1px solid #eaeaea",
                    border_radius="10px",
                )
            ),
            
            width="100%",
            spacing="5",
            padding_top="5em",
        ),
        size="3", # Controls the max width of the container
    )

# Finally, we tell Reflex to compile this into a real web app
app = rx.App()
app.add_page(index)