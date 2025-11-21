"""Terminal UI for the coding agent."""

import os
import sys
from prompt_toolkit import PromptSession
from prompt_toolkit.history import InMemoryHistory
from prompt_toolkit.styles import Style
from prompt_toolkit.formatted_text import HTML

from agent import CodingAgent


class TerminalUI:
    """Terminal UI for interacting with the coding agent."""

    def __init__(self, agent: CodingAgent):
        """Initialize the terminal UI.

        Args:
            agent: The coding agent instance
        """
        self.agent = agent
        self.session = PromptSession(history=InMemoryHistory())

        # Custom style
        self.style = Style.from_dict({
            'prompt': '#00aa00 bold',
            'agent': '#0088ff',
            'error': '#ff0000',
            'info': '#888888',
        })

    def print_banner(self):
        """Print the welcome banner."""
        banner = """
╔════════════════════════════════════════════════╗
║        DSPy Coding Agent v0.1                  ║
║  A simple agent for file ops and commands      ║
╚════════════════════════════════════════════════╝

Available commands:
  - Type your request naturally
  - 'help' - Show available tools
  - 'clear' - Clear conversation history
  - 'quit' or 'exit' - Exit the agent

"""
        print(banner)

    def print_help(self):
        """Print help information."""
        help_text = """
Available Tools:
  • read_file - Read the contents of a file
    Example: "read the file example.txt"

  • write_file - Write content to a file
    Example: "write 'hello world' to test.txt"

  • run_command - Execute a shell command
    Example: "run the command 'ls -la'"

  • list_directory - List contents of a directory
    Example: "list the current directory"

The agent uses DSPy to understand your request and select the right tool.
"""
        print(help_text)

    def run(self):
        """Run the terminal UI loop."""
        self.print_banner()

        while True:
            try:
                # Get user input
                user_input = self.session.prompt(
                    HTML('<prompt>You: </prompt>'),
                    style=self.style
                ).strip()

                # Handle empty input
                if not user_input:
                    continue

                # Handle special commands
                if user_input.lower() in ['quit', 'exit']:
                    print("\nGoodbye!")
                    break
                elif user_input.lower() == 'help':
                    self.print_help()
                    continue
                elif user_input.lower() == 'clear':
                    self.agent.clear_history()
                    print("\nConversation history cleared.")
                    continue

                # Process the request
                print()  # Blank line for readability
                response = self.agent.process_request(user_input)

                # Print the response
                print(f"\033[94mAgent:\033[0m {response}")
                print()  # Blank line for readability

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\033[91mError:\033[0m {str(e)}\n")


def main():
    """Main entry point for the terminal UI."""
    # Check for OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        print("\033[91mError:\033[0m OPENAI_API_KEY environment variable not set.")
        print("Please set it with: export OPENAI_API_KEY='your-api-key'")
        sys.exit(1)

    # Create the agent
    agent = CodingAgent()

    # Create and run the UI
    ui = TerminalUI(agent)
    ui.run()


if __name__ == "__main__":
    main()
