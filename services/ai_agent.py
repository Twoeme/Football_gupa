import os
import json
import logging
from typing import Optional
import requests
from models.schemas import MatchInput, BettingRecommendation

logger = logging.getLogger(__name__)

# Configurable via environment variables
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/generate")
DEFAULT_MODEL = os.environ.get("OLLAMA_MODEL", "kimi-k2.5:cloud")

def generate_betting_advice(match: MatchInput, model: str = DEFAULT_MODEL) -> Optional[BettingRecommendation]:
    """
    Calls the local Ollama model to generate betting advice based on match context.
    
    Args:
        match (MatchInput): Pydantic model containing all match details and odds.
        model (str): The name of the local Ollama model to use.
        
    Returns:
        BettingRecommendation: Pydantic model containing the recommended bet and reasoning.
    """
    prompt = f"""
    You are an expert World Cup betting assistant. 
    Analyze the following match data and provide a betting recommendation.
    
    Match: {match.team_a} vs {match.team_b}
    {match.team_a} Form: {match.team_a_recent_form}
    {match.team_b} Form: {match.team_b_recent_form}
    
    Odds: 
    - {match.team_a} Win: {match.odds_team_a}
    - Draw: {match.odds_draw}
    - {match.team_b} Win: {match.odds_team_b}
    
    Additional Context: {match.additional_context}
    
    Respond STRICTLY in JSON format with exactly three top-level keys matching this schema:
    {{
        "recommended_bet": "String, the specific bet recommended",
        "confidence_score": 85.5, // Float between 0 and 100
        "reasoning": "String, detailed explanation of why"
    }}
    Do not include any Markdown blocks, just the JSON string.
    """
    
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()
        
        result_text = response.json().get("response", "{}")
        
        # Parse the JSON returned by the model
        parsed_result = json.loads(result_text)
        
        # Map back to our Pydantic schema
        recommendation = BettingRecommendation(**parsed_result)
        logger.info(f"Successfully generated recommendation for {match.team_a} vs {match.team_b}")
        return recommendation
        
    except requests.exceptions.RequestException as e:
        logger.error(f"Error communicating with Ollama at {OLLAMA_URL}: {e}")
        return None
    except json.JSONDecodeError as e:
        logger.error(f"Error parsing Ollama response to JSON: {e}. Raw response: {result_text}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return None
