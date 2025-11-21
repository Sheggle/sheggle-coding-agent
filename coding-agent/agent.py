"""DSPy-based coding agent that can read, write, and execute commands."""

import json
import dspy
from typing import Any, Dict, Optional

from tools import TOOLS, TOOL_DESCRIPTIONS


class ToolSelector(dspy.Signature):
    """Select the appropriate tool and extract its arguments based on the user's request."""

    available_tools = dspy.InputField(desc="List of available tools and their descriptions")
    user_request = dspy.InputField(desc="The user's request")
    conversation_history = dspy.InputField(desc="Previous conversation context")

    tool_name = dspy.OutputField(desc="The name of the tool to use, or 'respond' if just answering")
    tool_args = dspy.OutputField(desc="JSON string of arguments for the tool (empty object if responding)")
    reasoning = dspy.OutputField(desc="Brief explanation of why this tool was chosen")


class CodingAgent:
    """A simple coding agent that can read, write files, and run commands."""

    def __init__(self, model: str = "gpt-4o-mini"):
        """Initialize the coding agent.

        Args:
            model: The OpenAI model to use
        """
        # Configure DSPy to use OpenAI
        self.lm = dspy.LM(f"openai/{model}")
        dspy.configure(lm=self.lm)

        # Create the tool selector module
        self.selector = dspy.ChainOfThought(ToolSelector)

        # Conversation history
        self.history = []

    def _format_tools(self) -> str:
        """Format available tools for the prompt."""
        return "\n".join([f"- {name}: {desc}" for name, desc in TOOL_DESCRIPTIONS.items()])

    def _format_history(self) -> str:
        """Format conversation history."""
        if not self.history:
            return "No previous conversation."

        history_str = []
        for entry in self.history[-5:]:  # Last 5 exchanges
            history_str.append(f"User: {entry['user']}")
            history_str.append(f"Agent: {entry['agent']}\n")

        return "\n".join(history_str)

    def process_request(self, user_input: str) -> str:
        """Process a user request and execute the appropriate tool.

        Args:
            user_input: The user's request

        Returns:
            The response from the agent
        """
        try:
            # Use DSPy to select the tool
            result = self.selector(
                available_tools=self._format_tools(),
                user_request=user_input,
                conversation_history=self._format_history()
            )

            tool_name = result.tool_name.strip()
            reasoning = result.reasoning

            # Parse tool arguments
            try:
                tool_args = json.loads(result.tool_args)
            except json.JSONDecodeError:
                tool_args = {}

            # Execute the tool if it's not just a response
            if tool_name in TOOLS:
                tool_func = TOOLS[tool_name]
                try:
                    tool_result = tool_func(**tool_args)
                    response = f"[Reasoning: {reasoning}]\n\n{tool_result}"
                except TypeError as e:
                    response = f"Error: Invalid arguments for {tool_name}: {str(e)}"
            elif tool_name.lower() == "respond":
                response = f"{reasoning}"
            else:
                response = f"Unknown tool: {tool_name}. Available tools: {', '.join(TOOLS.keys())}"

            # Add to history
            self.history.append({
                "user": user_input,
                "agent": response
            })

            return response

        except Exception as e:
            error_msg = f"Error processing request: {str(e)}"
            self.history.append({
                "user": user_input,
                "agent": error_msg
            })
            return error_msg

    def clear_history(self):
        """Clear the conversation history."""
        self.history = []
