from dataclasses import dataclass, asdict
from typing import Dict, Any, Optional, List
from enum import Enum
import json
from datetime import datetime


class MessageType(str, Enum):
    """Types of messages in the multi-agent system."""
    TASK_ASSIGNMENT = "task_assignment"
    COMPLETION_REPORT = "completion_report"
    ERROR_REPORT = "error_report"
    STATUS_CHECK = "status_check"
    HEALTH_CHECK = "health_check"
    PARTIAL_RESULT = "partial_result"


@dataclass
class TaskMessage:
    """Message sent from Supervisor to Worker."""
    message_id: str
    sender: str
    recipient: str
    type: MessageType
    task_name: str
    priority: int
    parameters: Dict[str, Any]
    timestamp: str

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        """Create TaskMessage from dictionary."""
        data['type'] = MessageType(data.get('type', MessageType.TASK_ASSIGNMENT))
        return cls(**data)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        data = asdict(self)
        data['type'] = self.type.value
        return data

    def to_json(self) -> str:
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), indent=2)


@dataclass
class ResultMessage:
    """Message sent from Worker to Supervisor."""
    message_id: str
    sender: str
    recipient: str
    type: MessageType
    related_message_id: str
    status: str  # SUCCESS, FAILURE, PARTIAL
    results: Dict[str, Any]
    execution_time_ms: int
    timestamp: str

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        """Create ResultMessage from dictionary."""
        data['type'] = MessageType(data.get('type', MessageType.COMPLETION_REPORT))
        return cls(**data)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        data = asdict(self)
        data['type'] = self.type.value
        return data

    def to_json(self) -> str:
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), indent=2)


@dataclass
class HealthCheckResponse:
    """Health check response from worker."""
    agent_id: str
    agent_name: str
    status: str  # healthy, degraded, unhealthy
    uptime_seconds: int
    tasks_completed: int
    ltm_size_kb: float
    timestamp: str

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)

    def to_json(self) -> str:
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), indent=2)


def create_task_message(
    sender: str,
    recipient: str,
    task_name: str,
    parameters: Dict[str, Any],
    priority: int = 1,
    message_type: MessageType = MessageType.TASK_ASSIGNMENT
) -> TaskMessage:
    """Helper function to create task messages."""
    import uuid
    return TaskMessage(
        message_id=str(uuid.uuid4()),
        sender=sender,
        recipient=recipient,
        type=message_type,
        task_name=task_name,
        priority=priority,
        parameters=parameters,
        timestamp=datetime.utcnow().isoformat() + "Z"
    )


def create_result_message(
    sender: str,
    related_message_id: str,
    status: str,
    results: Dict[str, Any],
    execution_time_ms: int = 0,
    message_type: MessageType = MessageType.COMPLETION_REPORT
) -> ResultMessage:
    """Helper function to create result messages."""
    import uuid
    return ResultMessage(
        message_id=str(uuid.uuid4()),
        sender=sender,
        recipient="SupervisorAgent_Main",
        type=message_type,
        related_message_id=related_message_id,
        status=status,
        results=results,
        execution_time_ms=execution_time_ms,
        timestamp=datetime.utcnow().isoformat() + "Z"
    )
