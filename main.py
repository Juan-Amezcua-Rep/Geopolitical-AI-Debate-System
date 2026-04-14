"""
Main entry point for the Geopolitical AI Debate System.
This script initializes the orchestrator and starts the debate simulation.
"""

import sys
from core.orchestrator import DebateOrchestrator

def main():
    """
    Initializes the debate environment and triggers the simulation.
    """
    print("==================================================")
    print("   GEOPOLITICAL AI DEBATE: REALISM VS LIBERALISM  ")
    print("==================================================\n")

    # Define the geopolitical topic for the agents to debate.
    # You can easily change this string to test different scenarios.
    debate_topic = (
        "The proliferation of nuclear weapons by state actors "
        "ultimately ensures global peace and stability through mutually assured destruction."
    )

    try:
        # Instantiate our orchestrator using the default model (gpt-4o-mini)
        print("[System] Initializing AutoGen Agents...")
        orchestrator = DebateOrchestrator(model_name="gpt-4o-mini")
        
        # Start the debate loop. We set max_rounds to 6 to ensure a thorough 
        # back-and-forth before the Judge steps in to conclude.
        print("[System] Starting the debate loop...\n")
        orchestrator.run_debate(topic=debate_topic, max_rounds=6)
        
        print("\n[System] Debate concluded successfully.")

    except ValueError as e:
        # Catch configuration errors, like a missing API key
        print(f"\n[Configuration Error]: {e}")
        print("Please check your .env file and ensure OPENAI_API_KEY is set.")
        sys.exit(1)
    except Exception as e:
        # Catch any unexpected runtime errors
        print(f"\n[Unexpected Error]: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()