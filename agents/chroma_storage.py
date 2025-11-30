"""
ChromaDB Storage Implementation for Wellness Agent
Provides persistent vector storage and semantic search capabilities
"""

import chromadb
from typing import List, Dict, Any, Optional
import json
import logging
from datetime import datetime
import os

logger = logging.getLogger(__name__)


class ChromaStorage:
    """
    ChromaDB storage client for wellness agent data persistence.
    Manages collections for wellness profiles, recommendations, analyses, and weather patterns.
    Uses ChromaDB with default embedding function.
    """
    
    def __init__(self, persist_dir: str = "./shared/chroma_db"):
        """
        Initialize ChromaDB client with persistent storage.
        
        Args:
            persist_dir: Directory path for persistent storage
        """
        self.persist_dir = persist_dir
        
        # Create directory if it doesn't exist
        os.makedirs(persist_dir, exist_ok=True)
        
        # Initialize Chroma with persistent storage (new API) - no custom embedding function
        # This uses ChromaDB's default embedding function
        self.client = chromadb.PersistentClient(path=persist_dir)
        
        # Initialize collections (without custom embedding function)
        self.collections = {
            "wellness_profiles": self.client.get_or_create_collection(
                name="wellness_profiles",
                metadata={"description": "User wellness profiles and health conditions"}
            ),
            "recommendations": self.client.get_or_create_collection(
                name="recommendations",
                metadata={"description": "Climate-specific wellness recommendations"}
            ),
            "analysis_history": self.client.get_or_create_collection(
                name="analysis_history",
                metadata={"description": "Historical wellness analyses and assessments"}
            ),
            "weather_patterns": self.client.get_or_create_collection(
                name="weather_patterns",
                metadata={"description": "Weather patterns and climate data"}
            )
        }
        
        logger.info(f"ChromaDB initialized with persistence at {persist_dir}")
    
    # ==================== Wellness Profiles ====================
    
    def save_wellness_profile(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        """
        Save a wellness profile to ChromaDB.
        
        Args:
            profile: Profile data including user_id, location, health_conditions, etc.
            
        Returns:
            Saved profile with metadata
        """
        user_id = profile.get("user_id", f"user_{datetime.now().timestamp()}")
        profile_text = json.dumps(profile)
        
        self.collections["wellness_profiles"].add(
            ids=[user_id],
            documents=[profile_text],
            metadatas=[{
                "location": profile.get("location", "unknown"),
                "created_at": datetime.now().isoformat(),
                "health_conditions": str(profile.get("health_conditions", []))
            }]
        )
        
        logger.debug(f"Saved wellness profile for {user_id}")
        return profile
    
    def search_similar_profiles(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for similar wellness profiles using semantic similarity.
        
        Args:
            query: Search query describing wellness profile characteristics
            limit: Maximum number of results to return
            
        Returns:
            List of similar profiles with similarity scores
        """
        results = self.collections["wellness_profiles"].query(
            query_texts=[query],
            n_results=limit
        )
        
        profiles = []
        if results and results["documents"]:
            for doc, distance in zip(results["documents"][0], results["distances"][0]):
                profile = json.loads(doc)
                profile["similarity_score"] = 1 - distance
                profiles.append(profile)
        
        logger.debug(f"Found {len(profiles)} similar profiles for query: {query}")
        return profiles
    
    # ==================== Recommendations ====================
    
    def save_recommendation(self, recommendation: Dict[str, Any]) -> Dict[str, Any]:
        """
        Save a wellness recommendation to ChromaDB.
        
        Args:
            recommendation: Recommendation data including location, temperature, activities, etc.
            
        Returns:
            Saved recommendation with metadata
        """
        rec_id = recommendation.get("recommendation_id", f"rec_{datetime.now().timestamp()}")
        rec_text = json.dumps(recommendation)
        
        self.collections["recommendations"].add(
            ids=[rec_id],
            documents=[rec_text],
            metadatas=[{
                "location": recommendation.get("location", "unknown"),
                "temperature_range": str(recommendation.get("temperature_range", "")),
                "risk_level": recommendation.get("risk_level", "moderate"),
                "created_at": datetime.now().isoformat()
            }]
        )
        
        logger.debug(f"Saved recommendation {rec_id}")
        return recommendation
    
    def search_recommendations(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for relevant recommendations using semantic similarity.
        
        Args:
            query: Search query (e.g., "hydration in hot weather", "cold climate exercise")
            limit: Maximum number of results to return
            
        Returns:
            List of relevant recommendations with similarity scores
        """
        results = self.collections["recommendations"].query(
            query_texts=[query],
            n_results=limit
        )
        
        recommendations = []
        if results and results["documents"]:
            for doc, distance in zip(results["documents"][0], results["distances"][0]):
                rec = json.loads(doc)
                rec["relevance_score"] = 1 - distance
                recommendations.append(rec)
        
        logger.debug(f"Found {len(recommendations)} recommendations for query: {query}")
        return recommendations
    
    # ==================== Analysis History ====================
    
    def save_analysis(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        Save a wellness analysis to ChromaDB.
        
        Args:
            analysis: Analysis data including location, temperature, recommendations, risk assessment
            
        Returns:
            Saved analysis with metadata
        """
        analysis_id = analysis.get("analysis_id", f"analysis_{datetime.now().timestamp()}")
        analysis_text = json.dumps(analysis)
        
        self.collections["analysis_history"].add(
            ids=[analysis_id],
            documents=[analysis_text],
            metadatas=[{
                "location": analysis.get("location", "unknown"),
                "temperature": str(analysis.get("temperature", "")),
                "risk_level": analysis.get("risk_level", "moderate"),
                "created_at": analysis.get("created_at", datetime.now().isoformat()),
                "activity_type": analysis.get("activity_type", "unknown")
            }]
        )
        
        logger.debug(f"Saved analysis {analysis_id}")
        return analysis
    
    def get_location_history(self, location: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Retrieve analysis history for a specific location.
        
        Args:
            location: Location name (e.g., "Dubai", "London")
            limit: Maximum number of records to return
            
        Returns:
            List of analyses for the specified location
        """
        results = self.collections["analysis_history"].query(
            query_texts=[location],
            n_results=limit
        )
        
        analyses = []
        if results and results["documents"]:
            for doc in results["documents"][0]:
                analysis = json.loads(doc)
                analyses.append(analysis)
        
        logger.debug(f"Retrieved {len(analyses)} analyses for location: {location}")
        return analyses
    
    # ==================== Weather Patterns ====================
    
    def save_weather_pattern(self, pattern: Dict[str, Any]) -> Dict[str, Any]:
        """
        Save a weather pattern to ChromaDB.
        
        Args:
            pattern: Weather pattern data including location, conditions, season, etc.
            
        Returns:
            Saved weather pattern with metadata
        """
        pattern_id = pattern.get("pattern_id", f"weather_{datetime.now().timestamp()}")
        pattern_text = json.dumps(pattern)
        
        self.collections["weather_patterns"].add(
            ids=[pattern_id],
            documents=[pattern_text],
            metadatas=[{
                "location": pattern.get("location", "unknown"),
                "season": pattern.get("season", "unknown"),
                "temperature_range": str(pattern.get("temperature_range", "")),
                "created_at": datetime.now().isoformat(),
                "weather_type": pattern.get("weather_type", "variable")
            }]
        )
        
        logger.debug(f"Saved weather pattern {pattern_id}")
        return pattern
    
    def search_weather_similar(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for similar weather patterns.
        
        Args:
            query: Search query describing weather conditions
            limit: Maximum number of results to return
            
        Returns:
            List of similar weather patterns with similarity scores
        """
        results = self.collections["weather_patterns"].query(
            query_texts=[query],
            n_results=limit
        )
        
        patterns = []
        if results and results["documents"]:
            for doc, distance in zip(results["documents"][0], results["distances"][0]):
                pattern = json.loads(doc)
                pattern["similarity_score"] = 1 - distance
                patterns.append(pattern)
        
        logger.debug(f"Found {len(patterns)} similar weather patterns for query: {query}")
        return patterns
    
    # ==================== Utilities ====================
    
    def get_storage_stats(self) -> Dict[str, Any]:
        """
        Get statistics about stored data.
        
        Returns:
            Dictionary with collection sizes and metadata
        """
        stats = {}
        for collection_name, collection in self.collections.items():
            count = collection.count()
            stats[collection_name] = count
        
        stats["total_records"] = sum(stats.values())
        logger.info(f"Storage stats: {stats}")
        return stats
    
    def clear_collection(self, collection_name: str) -> bool:
        """
        Clear all records from a specific collection.
        
        Args:
            collection_name: Name of the collection to clear
            
        Returns:
            Success status
        """
        if collection_name in self.collections:
            collection = self.collections[collection_name]
            # Get all IDs and delete them
            try:
                data = collection.get()
                if data and data.get("ids"):
                    collection.delete(ids=data["ids"])
                logger.info(f"Cleared {collection_name} collection")
                return True
            except Exception as e:
                logger.error(f"Error clearing {collection_name}: {e}")
                return False
        return False
    
    def persist(self) -> None:
        """Persist all collections to disk (automatic in PersistentClient)."""
        logger.info("ChromaDB data automatically persisted (PersistentClient)")
