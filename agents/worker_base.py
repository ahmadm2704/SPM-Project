from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import json
from datetime import datetime
import os
import logging

logger = logging.getLogger(__name__)


class AbstractWorkerAgent(ABC):
    """
    Abstract base class for all worker agents in the multi-agent system.
    Defines the interface and common functionality for worker agents.
    """

    def __init__(self, agent_id: str, agent_name: str, ltm_path: str = None):
        """
        Initialize worker agent.
        
        Args:
            agent_id: Unique identifier for the agent
            agent_name: Human-readable name for the agent
            ltm_path: Path to long-term memory storage
        """
        self.agent_id = agent_id
        self.agent_name = agent_name
        self.ltm_path = ltm_path or f"./shared/LTM/{agent_id}"
        self._ensure_ltm_directory()

    def _ensure_ltm_directory(self):
        """Ensure LTM directory exists."""
        os.makedirs(self.ltm_path, exist_ok=True)

    @abstractmethod
    def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a task assigned by the supervisor.
        Must be implemented by subclasses.
        
        Args:
            task: Task dictionary with required parameters
            
        Returns:
            Result dictionary with execution details
        """
        pass

    def search_ltm(self, query: str) -> Optional[Dict[str, Any]]:
        """
        Search long-term memory for cached results.
        
        Args:
            query: Search query/key
            
        Returns:
            Cached result if found, None otherwise
        """
        try:
            ltm_file = os.path.join(self.ltm_path, f"{query}.json")
            if os.path.exists(ltm_file):
                with open(ltm_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Error searching LTM: {e}")
        return None

    def store_ltm(self, query: str, result: Dict[str, Any]):
        """
        Store successful result in long-term memory.
        
        Args:
            query: Query key
            result: Result to store
        """
        try:
            ltm_file = os.path.join(self.ltm_path, f"{query}.json")
            with open(ltm_file, 'w') as f:
                json.dump(result, f, indent=2)
        except Exception as e:
            logger.error(f"Error storing in LTM: {e}")

    def format_response(
        self, 
        status: str, 
        related_message_id: str,
        results: Dict[str, Any],
        message_type: str = "completion_report"
    ) -> Dict[str, Any]:
        """
        Format response in standardized JSON format.
        
        Args:
            status: SUCCESS, FAILURE, or PARTIAL
            related_message_id: ID of the original task message
            results: Results data to return
            message_type: Type of message (completion_report, error_report, etc.)
            
        Returns:
            Formatted response dictionary
        """
        return {
            "message_id": self._generate_message_id(),
            "sender": f"{self.agent_name}",
            "recipient": "SupervisorAgent_Main",
            "type": message_type,
            "related_message_id": related_message_id,
            "status": status,
            "results": results,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }

    @staticmethod
    def _generate_message_id() -> str:
        """Generate unique message ID."""
        import uuid
        return str(uuid.uuid4())

    def log_execution(self, task_name: str, status: str, details: str = ""):
        """Log task execution for monitoring."""
        logger.info(f"[{self.agent_name}] {task_name}: {status} - {details}")
