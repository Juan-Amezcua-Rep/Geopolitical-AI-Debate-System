"""
This module contains the DebateOrchestrator class, responsible for 
instantiating the AutoGen agents, configuring the GroupChat, and 
managing the lifecycle of the geopolitical debate.
"""

from autogen import ConversableAgent, GroupChat, GroupChatManager

# Import our configuration and meticulously crafted prompts
from core.config import get_llm_config
from prompts.system_messages import (
    REALIST_SYSTEM_MESSAGE,
    LIBERAL_SYSTEM_MESSAGE,
    JUDGE_SYSTEM_MESSAGE
)

class DebateOrchestrator:
    """
    Orchestrates a multi-agent debate using Microsoft AutoGen.
    Manages the initialization of agents and the execution of the chat loop.
    """

    def __init__(self, model_name: str = "gpt-4o-mini"):
        """
        Initializes the orchestrator by fetching the LLM configuration
        and setting up the conversational agents.
        """
        self.llm_config = get_llm_config(model_name=model_name)
        self.realist_agent = None
        self.liberal_agent = None
        self.judge_agent = None
        
        self._initialize_agents()

    def _initialize_agents(self):
        """
        Private method to instantiate the three core AutoGen agents.
        Applies the system messages and termination conditions.
        """
        
        # 1. The Realist Agent
        self.realist_agent = ConversableAgent(
            name="Realist_Scholar",
            system_message=REALIST_SYSTEM_MESSAGE,
            llm_config=self.llm_config,
            human_input_mode="NEVER",
            description="A strict Realist scholar who argues from the perspective of state survival, hard power, and zero-sum politics."
        )

        # 2. The Liberal Agent
        self.liberal_agent = ConversableAgent(
            name="Liberal_Scholar",
            system_message=LIBERAL_SYSTEM_MESSAGE,
            llm_config=self.llm_config,
            human_input_mode="NEVER",
            description="A dedicated Liberal scholar who argues from the perspective of complex interdependence, absolute gains, and international institutions."
        )

        # 3. The Judge Agent
        self.judge_agent = ConversableAgent(
            name="Impartial_Judge",
            system_message=JUDGE_SYSTEM_MESSAGE,
            llm_config=self.llm_config,
            human_input_mode="NEVER",
            # The exact termination trigger we defined in Phase 2
            is_termination_msg=lambda msg: "That's enough!" in msg.get("content", ""),
            description="The impartial debate facilitator and judge who evaluates logical consistency and declares a winner."
        )

    def run_debate(self, topic: str, max_rounds: int = 6):
        """
        Sets up the GroupChat environment and starts the debate loop.
        
        Args:
            topic (str): The specific geopolitical issue to be debated.
            max_rounds (int): The maximum number of speaker turns before the chat forces a conclusion.
        """
        print(f"\n--- INITIATING DEBATE ORCHESTRATOR ---")
        print(f"Topic: {topic}\n")

        # Create the environment where all agents can "hear" each other
        group_chat = GroupChat(
            agents=[self.realist_agent, self.liberal_agent, self.judge_agent],
            messages=[],
            send_introductions=True,
            speaker_selection_method="auto",
            max_round=max_rounds
        )

        # The manager controls the flow of the conversation based on the LLM's logic
        group_chat_manager = GroupChatManager(
            groupchat=group_chat,
            llm_config=self.llm_config
        )

        # The initial prompt that kicks off the entire process
        initiation_message = (
            f"Welcome to the geopolitical debate. The topic is: '{topic}'. "
            "Realist and Liberal scholars, please present your opening arguments and cross-examine each other. "
            "Judge, please monitor the debate and declare a winner when a clear logical conclusion is reached or if they start repeating themselves."
        )

        # We use the Judge to initiate the chat, acting as the moderator introducing the topic
        chat_result = self.judge_agent.initiate_chat(
            group_chat_manager,
            message=initiation_message,
            summary_method="reflection_with_llm"
        )
        
        return chat_result