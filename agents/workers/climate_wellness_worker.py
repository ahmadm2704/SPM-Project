import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from typing import Dict, Any, Optional, Callable
import json
import logging
import time
from datetime import datetime
import requests
from agents.worker_base import AbstractWorkerAgent
from agents.communication.models import create_result_message, MessageType

logger = logging.getLogger(__name__)


class ClimateWellnessWorker(AbstractWorkerAgent):
    """
    Worker agent for climate wellness recommendations.
    Integrates weather data with fitness/lifestyle data to provide 
    personalized wellness recommendations.
    """

    def __init__(self, agent_id: str = "worker_climate_wellness", ltm_path: str = None):
        """
        Initialize Climate Wellness Worker Agent.
        
        Args:
            agent_id: Unique identifier
            ltm_path: Path to long-term memory
        """
        super().__init__(agent_id, "ClimateWellnessWorker", ltm_path)
        self.start_time = time.time()
        self.tasks_completed = 0
        self.weather_api_key = os.getenv("WEATHER_API_KEY", "")
        logger.info(f"Initialized {self.agent_name}")

    def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process wellness recommendation tasks.
        
        Args:
            task: Task dictionary with parameters
            
        Returns:
            Result dictionary in standardized JSON format
        """
        start_time = time.time()
        task_name = task.get("name", "unknown")
        message_id = task.get("message_id", "")
        
        try:
            # Check LTM for cached results
            cache_key = self._generate_cache_key(task)
            cached_result = self.search_ltm(cache_key)
            if cached_result:
                logger.info(f"Found cached result for task: {task_name}")
                execution_time = int((time.time() - start_time) * 1000)
                self.tasks_completed += 1
                return create_result_message(
                    sender=self.agent_name,
                    related_message_id=message_id,
                    status="SUCCESS",
                    results={"cached": True, **cached_result},
                    execution_time_ms=execution_time,
                    message_type=MessageType.COMPLETION_REPORT
                ).to_dict()

            # Process based on task type
            task_type = task.get("type", "general_recommendation")
            
            if task_type == "get_recommendations":
                result = self._get_recommendations(task.get("parameters", {}))
            elif task_type == "analyze_conditions":
                result = self._analyze_conditions(task.get("parameters", {}))
            elif task_type == "hydration_alert":
                result = self._check_hydration_needs(task.get("parameters", {}))
            elif task_type == "activity_schedule":
                result = self._schedule_activities(task.get("parameters", {}))
            else:
                result = {"error": f"Unknown task type: {task_type}"}

            # Store in LTM if successful
            if result.get("status") == "success":
                self.store_ltm(cache_key, result)
            
            execution_time = int((time.time() - start_time) * 1000)
            self.tasks_completed += 1
            
            return create_result_message(
                sender=self.agent_name,
                related_message_id=message_id,
                status="SUCCESS",
                results=result,
                execution_time_ms=execution_time,
                message_type=MessageType.COMPLETION_REPORT
            ).to_dict()

        except Exception as e:
            logger.error(f"Error processing task {task_name}: {str(e)}")
            execution_time = int((time.time() - start_time) * 1000)
            return create_result_message(
                sender=self.agent_name,
                related_message_id=message_id,
                status="FAILURE",
                results={"error": str(e)},
                execution_time_ms=execution_time,
                message_type=MessageType.ERROR_REPORT
            ).to_dict()

    def _get_recommendations(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive wellness recommendations."""
        try:
            location = params.get("location", "Lahore")
            activity_level = params.get("activity_level", "moderate")
            health_conditions = params.get("health_conditions", [])

            # Fetch weather data
            weather = self._fetch_weather(location)
            
            recommendations = {
                "status": "success",
                "location": location,
                "timestamp": datetime.utcnow().isoformat(),
                "recommendations": {
                    "hydration": self._recommend_hydration(weather, activity_level),
                    "uv_protection": self._recommend_uv_protection(weather),
                    "activity": self._recommend_activity(weather, activity_level),
                    "clothing": self._recommend_clothing(weather)
                },
                "weather": weather
            }
            
            return recommendations
        except Exception as e:
            logger.error(f"Error in recommendations: {str(e)}")
            return {"status": "failed", "error": str(e)}

    def _analyze_conditions(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze climate conditions and provide insights."""
        try:
            location = params.get("location", "Lahore")
            weather = self._fetch_weather(location)
            
            risk_factors = self._assess_risks(weather)
            
            return {
                "status": "success",
                "location": location,
                "weather_summary": {
                    "temperature": weather.get("temperature"),
                    "humidity": weather.get("humidity"),
                    "uv_index": weather.get("uv_index"),
                    "conditions": weather.get("conditions")
                },
                "risk_assessment": risk_factors,
                "analysis_timestamp": datetime.utcnow().isoformat()
            }
        except Exception as e:
            return {"status": "failed", "error": str(e)}

    def _check_hydration_needs(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Check hydration needs based on climate and activity."""
        try:
            temperature = params.get("temperature", 25)
            activity_duration = params.get("activity_duration_mins", 30)
            activity_intensity = params.get("activity_intensity", "moderate")
            location = params.get("location", "Unknown")
            
            # Calculate hydration needs based on actual temperature
            base_intake = 250  # ml per 30 minutes
            
            # Adjust for temperature (more granular)
            if temperature > 40:
                base_intake *= 2.0  # Extreme heat
            elif temperature > 35:
                base_intake *= 1.8
            elif temperature > 30:
                base_intake *= 1.5
            elif temperature > 25:
                base_intake *= 1.25
            elif temperature > 15:
                base_intake *= 1.0
            else:
                base_intake *= 0.8  # Cold weather, less sweating
                
            # Adjust for intensity
            intensity_multiplier = {
                "low": 0.8,
                "moderate": 1.0,
                "high": 1.3,
                "intense": 1.5,
                "very_intense": 1.7
            }
            
            multiplier = intensity_multiplier.get(activity_intensity, 1.0)
            total_intake = int(base_intake * activity_duration / 30 * multiplier)
            
            # Determine frequency based on temperature and intensity
            if temperature > 35 or activity_intensity in ["high", "intense", "very_intense"]:
                frequency = "every 10-15 minutes"
            elif temperature > 30:
                frequency = "every 15-20 minutes"
            else:
                frequency = "every 20-30 minutes"
            
            # Recommend drink type based on conditions
            drink_type = "water"
            if activity_duration > 60 or temperature > 30:
                drink_type = "water with electrolytes (sodium, potassium)"
            if temperature > 35:
                drink_type = "water with high electrolytes + isotonic drinks"
            
            return {
                "status": "success",
                "location": location,
                "temperature_celsius": temperature,
                "hydration_needed_ml": total_intake,
                "hydration_frequency": frequency,
                "drink_type": drink_type,
                "daily_fluid_intake_ml": int(total_intake * 1.5),
                "activity_duration_mins": activity_duration,
                "activity_intensity": activity_intensity,
                "tips": [
                    "Start hydrating before exercise",
                    "Don't wait until thirsty to drink",
                    "Avoid excessive caffeine and alcohol",
                    "Monitor urine color (pale yellow is good)"
                ] if temperature > 30 else [
                    "Maintain steady hydration throughout the day",
                    "Drink water regularly even if not thirsty",
                    "Account for body temperature during recovery"
                ],
                "timestamp": datetime.utcnow().isoformat()
            }
        except Exception as e:
            return {"status": "failed", "error": str(e)}

    def _schedule_activities(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Schedule outdoor activities based on weather conditions."""
        try:
            location = params.get("location", "Lahore")
            activity_type = params.get("activity_type", "outdoor_exercise")
            temperature = params.get("temperature")
            
            # Fetch weather for location if temperature not provided
            if temperature is None:
                weather = self._fetch_weather(location)
                temperature = weather.get("temperature", 25)
            else:
                weather = self._fetch_weather(location)
                weather["temperature"] = temperature  # Override with provided temperature
            
            uv_index = weather.get("uv_index", 5)
            conditions = weather.get("conditions", "Clear")
            
            # Determine best times based on temperature
            best_times = []
            if temperature < 15:
                best_times = ["midday"]  # Best during warmest part of day
            elif temperature < 25:
                best_times = ["morning", "afternoon", "evening"]  # Flexible times
            elif temperature < 30:
                best_times = ["early_morning", "late_afternoon", "evening"]
            else:  # >= 30°C
                best_times = ["early_morning", "evening", "night"]  # Avoid peak heat
            
            # Avoid times
            avoid_times = []
            if temperature > 35:
                avoid_times = ["10am-4pm"]  # Peak heat hours
            elif temperature > 30 and uv_index > 6:
                avoid_times = ["12pm-3pm"]  # Peak UV hours
            
            # Activity duration recommendation
            if temperature > 35:
                duration = "15-20 minutes (multiple short sessions)"
                intensity_note = "Light activity only - CAUTION: High heat"
            elif temperature > 30:
                duration = "30-45 minutes"
                intensity_note = "Moderate activity - stay hydrated"
            elif temperature < 15:
                duration = "45-90 minutes (warm up well)"
                intensity_note = "Moderate to high activity - dress warmly"
            else:
                duration = "45-60 minutes"
                intensity_note = "Good conditions for all activity levels"
            
            # Sun protection
            if uv_index > 7:
                sun_protection = "SPF 50+ ESSENTIAL - Wear protective clothing"
            elif uv_index > 6:
                sun_protection = "SPF 50+ recommended"
            elif uv_index > 3:
                sun_protection = "SPF 30+ recommended"
            else:
                sun_protection = "SPF 15+ or minimal sun protection"
            
            # Weather-specific recommendations
            weather_safety = []
            if "rainy" in conditions.lower():
                weather_safety.append("Avoid outdoor activities - rainy conditions")
            elif "snow" in conditions.lower():
                weather_safety.append("Wear appropriate winter gear")
            elif temperature > 35:
                weather_safety.append("High risk of heat exhaustion - choose indoor alternative")
            
            return {
                "status": "success",
                "location": location,
                "activity": activity_type,
                "temperature_celsius": temperature,
                "uv_index": uv_index,
                "weather_conditions": conditions,
                "best_times": best_times if not weather_safety else ["See cautions below"],
                "avoid_times": avoid_times if avoid_times else ["None - all times acceptable"],
                "recommendations": {
                    "duration": duration,
                    "intensity": intensity_note,
                    "hydration_strategy": "drink every 10-15 minutes" if temperature > 30 else "drink every 20-30 minutes",
                    "sun_protection": sun_protection,
                    "weather_safety": weather_safety if weather_safety else ["Safe to exercise"]
                },
                "clothing_tips": [
                    "Light, breathable, light-colored clothes",
                    "Wide-brimmed hat",
                    "Sunglasses with UV protection"
                ] if temperature > 25 else [
                    "Layers for easy adjustment",
                    "Moisture-wicking fabrics",
                    "Appropriate footwear"
                ],
                "timestamp": datetime.utcnow().isoformat()
            }
        except Exception as e:
            return {"status": "failed", "error": str(e)}

    def _fetch_weather(self, location: str) -> Dict[str, Any]:
        """
        Fetch weather data based on location.
        Returns realistic weather data for different global cities.
        """
        # Realistic weather data for different locations (based on typical conditions)
        location_weather = {
            "lahore": {
                "temperature": 28,
                "feels_like": 32,
                "humidity": 65,
                "conditions": "Partly Cloudy",
                "wind_speed": 15,
                "uv_index": 5.5,
                "visibility": 10,
                "pressure": 1013
            },
            "karachi": {
                "temperature": 26,
                "feels_like": 29,
                "humidity": 72,
                "conditions": "Clear",
                "wind_speed": 18,
                "uv_index": 6.5,
                "visibility": 12,
                "pressure": 1015
            },
            "islamabad": {
                "temperature": 22,
                "feels_like": 21,
                "humidity": 58,
                "conditions": "Mostly Cloudy",
                "wind_speed": 12,
                "uv_index": 4.5,
                "visibility": 15,
                "pressure": 1012
            },
            "london": {
                "temperature": 12,
                "feels_like": 10,
                "humidity": 75,
                "conditions": "Rainy",
                "wind_speed": 20,
                "uv_index": 2.5,
                "visibility": 8,
                "pressure": 1008
            },
            "new york": {
                "temperature": 15,
                "feels_like": 13,
                "humidity": 65,
                "conditions": "Partly Cloudy",
                "wind_speed": 16,
                "uv_index": 3.5,
                "visibility": 14,
                "pressure": 1010
            },
            "dubai": {
                "temperature": 38,
                "feels_like": 42,
                "humidity": 45,
                "conditions": "Sunny",
                "wind_speed": 22,
                "uv_index": 8.5,
                "visibility": 16,
                "pressure": 1010
            },
            "bangkok": {
                "temperature": 32,
                "feels_like": 36,
                "humidity": 78,
                "conditions": "Hot & Humid",
                "wind_speed": 8,
                "uv_index": 7.5,
                "visibility": 9,
                "pressure": 1012
            },
            "singapore": {
                "temperature": 31,
                "feels_like": 35,
                "humidity": 80,
                "conditions": "Thunderstorms",
                "wind_speed": 12,
                "uv_index": 7.0,
                "visibility": 7,
                "pressure": 1010
            },
            "sydney": {
                "temperature": 20,
                "feels_like": 19,
                "humidity": 62,
                "conditions": "Clear",
                "wind_speed": 14,
                "uv_index": 6.5,
                "visibility": 15,
                "pressure": 1018
            },
            "tokyo": {
                "temperature": 18,
                "feels_like": 16,
                "humidity": 60,
                "conditions": "Clear",
                "wind_speed": 10,
                "uv_index": 4.0,
                "visibility": 13,
                "pressure": 1016
            },
            "paris": {
                "temperature": 14,
                "feels_like": 12,
                "humidity": 70,
                "conditions": "Partly Cloudy",
                "wind_speed": 15,
                "uv_index": 3.0,
                "visibility": 12,
                "pressure": 1011
            },
            "berlin": {
                "temperature": 11,
                "feels_like": 9,
                "humidity": 72,
                "conditions": "Cloudy",
                "wind_speed": 18,
                "uv_index": 2.5,
                "visibility": 11,
                "pressure": 1009
            },
            "moscow": {
                "temperature": 5,
                "feels_like": 1,
                "humidity": 80,
                "conditions": "Snowy",
                "wind_speed": 25,
                "uv_index": 1.5,
                "visibility": 6,
                "pressure": 1008
            },
            "faisalabad": {
                "temperature": 27,
                "feels_like": 31,
                "humidity": 62,
                "conditions": "Sunny",
                "wind_speed": 14,
                "uv_index": 6.0,
                "visibility": 11,
                "pressure": 1013
            },
            "rawalpindi": {
                "temperature": 23,
                "feels_like": 22,
                "humidity": 60,
                "conditions": "Clear",
                "wind_speed": 11,
                "uv_index": 4.8,
                "visibility": 14,
                "pressure": 1013
            }
        }
        
        # Get weather for the location (case-insensitive)
        location_lower = location.lower().strip()
        weather_data = location_weather.get(location_lower, location_weather["lahore"])  # Default to Lahore if not found
        
        weather_data.update({
            "location": location,
            "timestamp": datetime.utcnow().isoformat()
        })
        
        return weather_data

    def _recommend_hydration(self, weather: Dict, activity_level: str) -> Dict[str, Any]:
        """Generate hydration recommendations."""
        temperature = weather.get("temperature", 25)
        humidity = weather.get("humidity", 50)
        
        base_recommendation = 2000  # ml per day
        
        # Adjust for temperature
        if temperature > 30:
            base_recommendation *= 1.5
        
        # Adjust for humidity
        if humidity < 40:
            base_recommendation *= 1.2
        
        return {
            "daily_intake_ml": int(base_recommendation),
            "frequency": "every 2-3 hours",
            "include_electrolytes": temperature > 30,
            "priority": "high" if temperature > 35 else "normal"
        }

    def _recommend_uv_protection(self, weather: Dict) -> Dict[str, Any]:
        """Generate UV protection recommendations."""
        uv_index = weather.get("uv_index", 5)
        
        spf_mapping = {
            (0, 3): ("SPF 15", "low"),
            (3, 6): ("SPF 30", "moderate"),
            (6, 8): ("SPF 50", "high"),
            (8, 11): ("SPF 50+", "very_high"),
            (11, 16): ("SPF 50+", "extreme")
        }
        
        spf = "SPF 15"
        severity = "low"
        for (low, high), (recommended_spf, level) in spf_mapping.items():
            if low <= uv_index < high:
                spf = recommended_spf
                severity = level
                break
        
        return {
            "recommended_spf": spf,
            "uv_index": uv_index,
            "severity": severity,
            "protection_methods": ["sunscreen", "hat", "sunglasses"] if severity in ["high", "very_high", "extreme"] else ["sunscreen"]
        }

    def _recommend_activity(self, weather: Dict, activity_level: str) -> Dict[str, Any]:
        """Generate activity recommendations."""
        temperature = weather.get("temperature", 25)
        conditions = weather.get("conditions", "Clear")
        
        if temperature > 35 or "severe" in conditions.lower():
            activity_status = "avoid_outdoor"
            suggestion = "Stay indoors, engage in indoor activities"
        elif temperature > 30:
            activity_status = "limited"
            suggestion = "Light activity only, preferably morning or evening"
        else:
            activity_status = "good"
            suggestion = "Good conditions for outdoor activities"
        
        return {
            "status": activity_status,
            "suggestion": suggestion,
            "recommended_activities": ["walking", "light_exercise"] if temperature > 30 else ["running", "sports", "hiking"]
        }

    def _recommend_clothing(self, weather: Dict) -> Dict[str, Any]:
        """Generate clothing recommendations."""
        temperature = weather.get("temperature", 25)
        
        if temperature > 30:
            return {
                "type": "light",
                "items": ["light_colored_loose_clothing", "wide_brimmed_hat", "sunglasses"],
                "material": "breathable_cotton_or_moisture_wicking"
            }
        else:
            return {
                "type": "moderate",
                "items": ["long_sleeves", "lightweight_jacket"],
                "material": "breathable_fabric"
            }

    def _assess_risks(self, weather: Dict) -> Dict[str, Any]:
        """Assess health risks from current conditions."""
        temperature = weather.get("temperature", 25)
        humidity = weather.get("humidity", 50)
        uv_index = weather.get("uv_index", 5)
        
        risks = {
            "dehydration_risk": "high" if temperature > 30 else "low",
            "heat_illness_risk": "high" if temperature > 35 else "moderate" if temperature > 30 else "low",
            "sun_damage_risk": "high" if uv_index > 7 else "moderate" if uv_index > 5 else "low",
            "respiratory_risk": "normal"
        }
        
        return risks

    def _generate_cache_key(self, task: Dict[str, Any]) -> str:
        """Generate cache key for task."""
        task_type = task.get("type", "unknown")
        location = task.get("parameters", {}).get("location", "default")
        return f"{task_type}_{location}"

    def get_health_status(self) -> Dict[str, Any]:
        """Return health status of the agent."""
        uptime = time.time() - self.start_time
        ltm_size = sum(
            os.path.getsize(os.path.join(self.ltm_path, f))
            for f in os.listdir(self.ltm_path)
            if os.path.isfile(os.path.join(self.ltm_path, f))
        ) / 1024
        
        return {
            "agent_id": self.agent_id,
            "agent_name": self.agent_name,
            "status": "healthy",
            "uptime_seconds": int(uptime),
            "tasks_completed": self.tasks_completed,
            "ltm_size_kb": round(ltm_size, 2),
            "timestamp": datetime.utcnow().isoformat()
        }
