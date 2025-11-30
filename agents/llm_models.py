"""
LLM Models Integration - Gemini API for Climate Wellness Agent
"""

import os
import logging
from typing import Optional, Dict, Any
from datetime import datetime
import google.generativeai as genai
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)


class GeminiConfig(BaseModel):
    """Configuration for Gemini API"""
    api_key: Optional[str] = Field(default_factory=lambda: os.getenv("GEMINI_API_KEY"))
    model_name: str = "gemini-2.5-flash"
    temperature: float = 0.7
    max_tokens: int = 1000
    top_p: float = 0.95
    top_k: int = 40


class GeminiLLM:
    """
    Wrapper for Google Gemini API for climate wellness recommendations.
    Uses the free tier of Gemini API.
    """

    def __init__(self, config: Optional[GeminiConfig] = None):
        """
        Initialize Gemini LLM.
        
        Args:
            config: GeminiConfig instance with API settings
        """
        self.config = config or GeminiConfig()
        
        if not self.config.api_key:
            raise ValueError(
                "GEMINI_API_KEY not found. Please set it in environment variables."
            )
        
        # Configure Gemini API
        genai.configure(api_key=self.config.api_key)
        self.model = genai.GenerativeModel(self.config.model_name)
        
        logger.info(f"Gemini LLM initialized with model: {self.config.model_name}")

    def generate_recommendations(
        self,
        location: str,
        temperature: float,
        activity_level: str,
        activity_duration: int,
        health_conditions: Optional[list] = None
    ) -> Dict[str, Any]:
        """
        Generate AI-powered wellness recommendations using Gemini.
        
        Args:
            location: User's location
            temperature: Current temperature in Celsius
            activity_level: Low, Moderate, or High
            activity_duration: Duration of activity in minutes
            health_conditions: List of health conditions
            
        Returns:
            Dictionary with recommendations
        """
        try:
            health_info = ", ".join(health_conditions) if health_conditions else "None reported"
            
            prompt = f"""Based on the following climate and health information, provide personalized wellness recommendations:

Location: {location}
Current Temperature: {temperature}°C
Activity Level: {activity_level}
Activity Duration: {activity_duration} minutes
Health Conditions: {health_info}

Please provide recommendations for:
1. Hydration needs (specific ml amount based on conditions)
2. Sun protection (SPF rating and methods)
3. Clothing recommendations (specific types)
4. Activity suitability (recommended or avoid)
5. Special precautions (if any)

Format your response as a structured recommendation with clear sections."""

            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=self.config.temperature,
                    max_output_tokens=self.config.max_tokens,
                    top_p=self.config.top_p,
                    top_k=self.config.top_k,
                ),
            )

            return {
                "status": "success",
                "location": location,
                "recommendations": response.text,
                "temperature": temperature,
                "activity_level": activity_level,
                "timestamp": datetime.utcnow().isoformat()
            }

        except Exception as e:
            logger.error(f"Error generating recommendations: {str(e)}")
            return {
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }

    def analyze_weather_conditions(
        self,
        location: str,
        temperature: float,
        humidity: float,
        conditions: str,
        uv_index: float
    ) -> Dict[str, Any]:
        """
        Analyze weather conditions and provide health insights using Gemini.
        
        Args:
            location: Location name
            temperature: Temperature in Celsius
            humidity: Humidity percentage
            conditions: Weather conditions description
            uv_index: UV index value
            
        Returns:
            Dictionary with analysis and risk assessment
        """
        try:
            prompt = f"""Analyze the following weather conditions and provide health and activity recommendations:

Location: {location}
Temperature: {temperature}°C
Humidity: {humidity}%
Conditions: {conditions}
UV Index: {uv_index}

Please analyze:
1. Overall health risks (heat exhaustion, dehydration, sun exposure, cold stress)
2. Activity suitability and recommended times
3. Special precautions needed
4. Hydration recommendations
5. Clothing and protection advice

Provide a comprehensive but concise analysis."""

            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=self.config.temperature,
                    max_output_tokens=self.config.max_tokens,
                    top_p=self.config.top_p,
                    top_k=self.config.top_k,
                ),
            )

            return {
                "status": "success",
                "location": location,
                "analysis": response.text,
                "weather_data": {
                    "temperature": temperature,
                    "humidity": humidity,
                    "conditions": conditions,
                    "uv_index": uv_index
                },
                "timestamp": datetime.utcnow().isoformat()
            }

        except Exception as e:
            logger.error(f"Error analyzing weather: {str(e)}")
            return {
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }

    def optimize_activity_schedule(
        self,
        location: str,
        activity_type: str,
        activity_duration: int,
        temperature: float,
        uv_index: float
    ) -> Dict[str, Any]:
        """
        Optimize activity schedule using AI analysis with Gemini.
        
        Args:
            location: Location name
            activity_type: Type of activity (e.g., outdoor_exercise, sports)
            activity_duration: Duration in minutes
            temperature: Current temperature
            uv_index: UV index
            
        Returns:
            Dictionary with optimized schedule recommendations
        """
        try:
            prompt = f"""Create an optimized activity schedule based on current weather conditions:

Location: {location}
Activity Type: {activity_type}
Planned Duration: {activity_duration} minutes
Temperature: {temperature}°C
UV Index: {uv_index}

Please provide:
1. Best times of day for this activity
2. Times to avoid
3. Recommended duration adjustments
4. Required protective equipment
5. Hydration and rest breaks schedule
6. Alternative indoor activities if weather is unfavorable

Provide practical, specific recommendations."""

            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=self.config.temperature,
                    max_output_tokens=self.config.max_tokens,
                    top_p=self.config.top_p,
                    top_k=self.config.top_k,
                ),
            )

            return {
                "status": "success",
                "location": location,
                "activity_type": activity_type,
                "optimized_schedule": response.text,
                "conditions": {
                    "temperature": temperature,
                    "uv_index": uv_index,
                    "duration_minutes": activity_duration
                },
                "timestamp": datetime.utcnow().isoformat()
            }

        except Exception as e:
            logger.error(f"Error optimizing activity schedule: {str(e)}")
            return {
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }

    def assess_hydration_needs(
        self,
        temperature: float,
        activity_duration: int,
        activity_intensity: str,
        humidity: float
    ) -> Dict[str, Any]:
        """
        AI-powered hydration assessment using Gemini.
        
        Args:
            temperature: Temperature in Celsius
            activity_duration: Duration in minutes
            activity_intensity: Low, Moderate, High, or Very Intense
            humidity: Humidity percentage
            
        Returns:
            Dictionary with hydration recommendations
        """
        try:
            prompt = f"""Create a detailed hydration plan based on activity conditions:

Temperature: {temperature}°C
Activity Duration: {activity_duration} minutes
Activity Intensity: {activity_intensity}
Humidity: {humidity}%

Please provide:
1. Total water intake needed (in ml)
2. Drinking schedule (frequency and amounts)
3. Electrolyte recommendations
4. Signs of dehydration to watch for
5. Post-activity hydration plan

Be specific with ml amounts and time intervals."""

            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=self.config.temperature,
                    max_output_tokens=self.config.max_tokens,
                    top_p=self.config.top_p,
                    top_k=self.config.top_k,
                ),
            )

            return {
                "status": "success",
                "hydration_plan": response.text,
                "conditions": {
                    "temperature": temperature,
                    "duration_minutes": activity_duration,
                    "intensity": activity_intensity,
                    "humidity": humidity
                },
                "timestamp": datetime.utcnow().isoformat()
            }

        except Exception as e:
            logger.error(f"Error assessing hydration needs: {str(e)}")
            return {
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }

    def test_connection(self) -> bool:
        """
        Test Gemini API connection.
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            response = self.model.generate_content("Say 'Connected to Gemini API' in one sentence.")
            return response is not None and len(response.text) > 0
        except Exception as e:
            logger.error(f"Gemini API connection test failed: {str(e)}")
            return False
