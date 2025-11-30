"""
Multi-Agent System - Agents Package
"""

from agents.worker_base import AbstractWorkerAgent
from agents.workers.climate_wellness_worker import ClimateWellnessWorker

__all__ = [
    'AbstractWorkerAgent',
    'ClimateWellnessWorker',
]

__version__ = '1.0.0'
