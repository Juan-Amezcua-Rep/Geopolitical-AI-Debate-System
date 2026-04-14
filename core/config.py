import os
from dotenv import load_dotenv

# Load environment variables from the .env file at startup
load_dotenv()

def get_llm_config(model_name: str = "gpt-4o-mini") -> dict:
    """
    Generates the configuration dictionary required by AutoGen agents.
    
    Args:
        model_name (str): The name of the OpenAI model to use. 
                          Defaults to "gpt-4o-mini" for cost-efficiency, 
                          but can be overridden to "gpt-4o" for deeper reasoning.
                          
    Returns:
        dict: The LLM configuration required by AutoGen's ConversableAgent.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        raise ValueError("CRITICAL: OPENAI_API_KEY is missing from the environment variables.")

    # AutoGen expects a list of configurations
    config_list = [
        {
            "model": model_name,
            "api_key": api_key
        }
    ]

    return {
        "config_list": config_list,
        # Temperature 0.7 allows for creative, philosophical rhetoric 
        # while maintaining logical structure.
        "temperature": 0.7, 
        "timeout": 120,
    }