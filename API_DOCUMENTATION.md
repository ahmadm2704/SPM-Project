# Climate Wellness Agent - API Documentation

## Overview

The Climate Wellness Agent provides REST API endpoints for weather-based wellness recommendations.

## Base URL
```
http://localhost:5000/api
```

## Health Check Endpoint

**GET /api/health**

Check agent health status.

Response:
```json
{
  "agent_id": "climate_wellness_worker_001",
  "agent_name": "ClimateWellnessWorker",
  "status": "healthy",
  "uptime_seconds": 3600,
  "tasks_completed": 45,
  "ltm_size_kb": 128.5
}
```

## Agent Information

**GET /api/agent/info**

Get agent capabilities and metadata.

Response:
```json
{
  "agent_id": "climate_wellness_worker_001",
  "agent_name": "ClimateWellnessWorker",
  "capabilities": [
    "get_recommendations",
    "analyze_conditions",
    "hydration_alert",
    "activity_schedule"
  ],
  "version": "1.0.0",
  "status": "online"
}
```

## Recommendations

**POST /api/recommendations**

Get wellness recommendations based on location and activity level.

Request:
```json
{
  "location": "Lahore",
  "activity_level": "moderate",
  "health_conditions": []
}
```

Response includes:
- Hydration recommendations
- UV protection guidelines
- Activity suggestions
- Clothing recommendations
- Current weather data

## Weather Analysis

**POST /api/analyze-weather**

Analyze weather conditions and assess health risks.

Request:
```json
{
  "location": "Lahore"
}
```

Response includes:
- Weather summary (temperature, humidity, UV index)
- Risk assessment (dehydration, heat illness, sun damage)

## Hydration Check

**POST /api/hydration-check**

Calculate hydration needs based on activity and temperature.

Request:
```json
{
  "temperature": 30,
  "activity_duration_mins": 60,
  "activity_intensity": "moderate"
}
```

Response:
```json
{
  "hydration_needed_ml": 1800,
  "hydration_frequency": "every 15-20 minutes",
  "drink_type": "water with electrolytes"
}
```

## Activity Scheduling

**POST /api/schedule-activity**

Schedule outdoor activities based on weather.

Request:
```json
{
  "location": "Lahore",
  "activity_type": "outdoor_exercise"
}
```

Response includes:
- Best times for activity
- Times to avoid
- Duration recommendations
- Hydration strategy
- Sun protection requirements

## Process Task

**POST /api/process-task**

Send task directly to worker in supervisor format.

Request format follows standard task message structure.

## Memory Statistics

**GET /api/ltm-stats**

Get long-term memory statistics.

Response:
```json
{
  "ltm_path": "./shared/LTM/climate_wellness",
  "cached_items": 15,
  "total_size_kb": 45.23
}
```

## Task Template

**GET /api/task-template**

Get template for supervisor task messages.

## Test Sample

**GET /api/test-sample**

Run test with sample recommendation data.

## Response Format

All responses follow standard format:

```json
{
  "message_id": "uuid",
  "sender": "ClimateWellnessWorker",
  "recipient": "SupervisorAgent_Main",
  "type": "completion_report",
  "related_message_id": "original_message_id",
  "status": "SUCCESS|FAILURE|PARTIAL",
  "results": {...},
  "execution_time_ms": 1234,
  "timestamp": "2025-11-23T10:30:00Z"
}
```

## Error Handling

Standard HTTP status codes:
- 200: Success
- 400: Bad request
- 404: Not found
- 500: Server error

Error response:
```json
{
  "error": "Error message here",
  "timestamp": "2025-11-23T10:30:00Z"
}
```
