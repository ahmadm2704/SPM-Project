# Personal Climate Wellness Agent - Worker Agent Implementation

## Project Overview

The **Personal Climate Wellness Agent** is an AI-driven multi-agent system that integrates weather and lifestyle data to provide personalized wellness recommendations. This implementation focuses on the **Worker Agent** component, which processes climate-related wellness tasks in a supervisor-worker architecture.

### Key Features

- **Intelligent Recommendations**: Provides personalized wellness advice based on weather conditions
- **Memory Management**: Short-term and long-term memory for improved performance
- **JSON API Communication**: Standard JSON protocol for supervisor-worker interaction
- **Web Dashboard**: Interactive frontend for testing and monitoring
- **Health Monitoring**: Real-time agent health status and metrics
- **Scalable Architecture**: Built with LangGraph for complex agent workflows

## Project Structure

```
personal-climate-wellness-agent/
├── agents/
│   ├── worker_base.py                 # Abstract base class for workers
│   ├── communication/
│   │   └── models.py                  # Message models and protocols
│   └── workers/
│       └── climate_wellness_worker.py  # Main worker agent
├── app.py                             # Flask backend
├── static/
│   ├── style.css                      # Frontend styling
│   └── script.js                      # Frontend interactivity
├── templates/
│   └── index.html                     # Dashboard HTML
├── config/
│   ├── settings.yaml                  # Global settings
│   └── agent_config.json              # Agent configuration
├── shared/
│   └── LTM/                           # Long-term memory storage
├── requirements.txt                   # Python dependencies
├── README.md                          # This file
└── .env                               # Environment variables (create this)
```

## Specifications

### Agent Capabilities

1. **get_recommendations**: Generate comprehensive wellness recommendations
2. **analyze_conditions**: Analyze weather conditions and assess health risks
3. **hydration_alert**: Calculate hydration needs based on activity
4. **activity_schedule**: Schedule outdoor activities based on weather

### Technology Stack

- **Backend**: Flask 2.3.3
- **Agent Framework**: LangGraph + LangChain
- **LLM Integration**: Google Gemini API (Free)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Data Format**: JSON
- **Memory**: File-based (LTM)

### Communication Protocol

#### Request Format (Supervisor → Worker)

```json
{
  "message_id": "uuid-here",
  "sender": "SupervisorAgent_Main",
  "recipient": "ClimateWellnessWorker",
  "type": "task_assignment",
  "task": {
    "name": "get_recommendations",
    "type": "get_recommendations",
    "priority": 1,
    "parameters": {
      "location": "Lahore",
      "activity_level": "moderate",
      "health_conditions": []
    }
  },
  "timestamp": "2025-11-23T10:30:00Z"
}
```

#### Response Format (Worker → Supervisor)

```json
{
  "message_id": "uuid-here",
  "sender": "ClimateWellnessWorker",
  "recipient": "SupervisorAgent_Main",
  "type": "completion_report",
  "related_message_id": "original-message-uuid",
  "status": "SUCCESS",
  "results": {
    "location": "Lahore",
    "recommendations": {
      "hydration": {...},
      "uv_protection": {...},
      "activity": {...},
      "clothing": {...}
    },
    "weather": {...}
  },
  "timestamp": "2025-11-23T10:30:02Z"
}
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- Virtual Environment (recommended)

### Installation

1. **Clone or navigate to project directory**
   ```bash
   cd personal-climate-wellness-agent
   ```

2. **Create virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file**
   ```bash
   cp .env.example .env  # Or create manually
   ```

   Add your configuration:
   ```
   FLASK_ENV=development
   WEATHER_API_KEY=your_api_key_here
   GEMINI_API_KEY=your_gemini_api_key
   ```

5. **Create necessary directories**
   ```bash
   mkdir -p shared/LTM/climate_wellness
   mkdir -p config
   ```

## Running the Application

### Development Mode

```bash
python app.py
```

The application will start on `http://localhost:5000`

### Production Mode

```bash
# Using Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## API Endpoints

### Health & Status

- `GET /api/health` - Agent health status
- `GET /api/agent/info` - Agent information and capabilities

### Wellness Operations

- `POST /api/recommendations` - Get wellness recommendations
- `POST /api/analyze-weather` - Analyze weather conditions
- `POST /api/hydration-check` - Check hydration needs
- `POST /api/schedule-activity` - Schedule outdoor activities

### Memory & Monitoring

- `GET /api/ltm-stats` - Long-term memory statistics
- `GET /api/task-template` - Get task message template
- `GET /api/test-sample` - Run test with sample data

## Usage Examples

### Get Wellness Recommendations

```bash
curl -X POST http://localhost:5000/api/recommendations \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Lahore",
    "activity_level": "moderate",
    "health_conditions": []
  }'
```

### Check Hydration Needs

```bash
curl -X POST http://localhost:5000/api/hydration-check \
  -H "Content-Type: application/json" \
  -d '{
    "temperature": 30,
    "activity_duration_mins": 60,
    "activity_intensity": "moderate"
  }'
```

### Analyze Weather Conditions

```bash
curl -X POST http://localhost:5000/api/analyze-weather \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Lahore"
  }'
```

## Frontend Dashboard

Access the interactive dashboard at `http://localhost:5000/`

### Dashboard Features

- Real-time agent health monitoring
- Interactive forms for all agent capabilities
- JSON result viewing
- Long-term memory statistics
- Formatted recommendations display

## Memory Management

### Short-Term Memory (STM)

- Maintained by the Supervisor agent
- Preserves conversation context
- Configurable window size

### Long-Term Memory (LTM)

- Stored in `shared/LTM/climate_wellness/`
- Cached successful recommendations
- JSON file format with query keys
- Improves response speed and learning

## Integration with Supervisor

The worker agent expects task assignments in the standardized JSON format. The supervisor can:

1. Create task messages with task details
2. Send to the worker via HTTP POST
3. Receive responses in standard format
4. Store completed tasks in registry

### Example Integration

```python
# Supervisor sending task to worker
import requests

task = {
    "message_id": "msg-123",
    "sender": "SupervisorAgent_Main",
    "recipient": "ClimateWellnessWorker",
    "type": "task_assignment",
    "task": {
        "name": "get_recommendations",
        "type": "get_recommendations",
        "priority": 1,
        "parameters": {
            "location": "Lahore",
            "activity_level": "moderate",
            "health_conditions": []
        }
    },
    "timestamp": "2025-11-23T10:30:00Z"
}

response = requests.post(
    'http://localhost:5000/api/process-task',
    json=task
)

print(response.json())
```

## Testing

### Unit Tests

Run tests with pytest (if implemented):
```bash
pytest tests/
```

### Integration Testing

1. Start the agent: `python app.py`
2. Visit dashboard: `http://localhost:5000/`
3. Test each endpoint using the interactive forms
4. Verify JSON responses match protocol

### Health Check

```bash
curl http://localhost:5000/api/health
```

Expected response:
```json
{
  "agent_id": "climate_wellness_worker_001",
  "agent_name": "ClimateWellnessWorker",
  "status": "healthy",
  "uptime_seconds": 1234,
  "tasks_completed": 10,
  "ltm_size_kb": 45.23,
  "timestamp": "2025-11-23T10:30:00Z"
}
```

## Configuration

### Agent Configuration (config/agent_config.json)

```json
{
  "agent_id": "climate_wellness_worker_001",
  "agent_name": "ClimateWellnessWorker",
  "ltm_enabled": true,
  "ltm_path": "./shared/LTM/climate_wellness",
  "cache_ttl_seconds": 3600,
  "capabilities": [
    "get_recommendations",
    "analyze_conditions",
    "hydration_alert",
    "activity_schedule"
  ]
}
```

### Global Settings (config/settings.yaml)

```yaml
app:
  name: Climate Wellness Agent
  version: 1.0.0
  debug: true

agent:
  worker_agents:
    - climate_wellness
  heartbeat_interval: 30

memory:
  ltm_enabled: true
  ltm_cleanup_interval: 86400
```

## Performance Optimization

1. **Caching**: Results cached in LTM for identical queries
2. **Async Processing**: Flask can handle concurrent requests
3. **Error Handling**: Graceful fallbacks for API failures
4. **Logging**: Comprehensive logging for debugging

## Troubleshooting

### Agent won't start
- Verify Python version (3.8+)
- Check all dependencies: `pip list`
- Verify port 5000 is available

### API errors
- Check Flask app logs for details
- Verify request JSON format matches specification
- Ensure all required parameters are provided

### Memory issues
- Check LTM directory size: `du -sh shared/LTM/`
- Clear old cache files if needed
- Monitor with `/api/ltm-stats`

### Frontend not loading
- Verify templates and static folders exist
- Check browser console for JavaScript errors
- Ensure Flask is running

## Deliverables

This project fulfills all semester project requirements:

1. **Project Report** (30%)
   - System design and architecture
   - Memory strategy documentation
   - API contracts and integration plan
   - Progress tracking and lessons learned

2. **Code & Working Prototype** (50%)
   - Fully functional worker agent
   - REST API endpoints
   - Web dashboard
   - Comprehensive documentation

3. **Presentation & Live Demonstration** (20%)
   - Live agent responding to requests
   - Dashboard demonstration
   - Team participation capability

## Team Roles

- **Project Manager**: Coordinates project timeline and deliverables
- **Backend Developer**: Implements agent logic and API
- **Frontend Developer**: Creates dashboard and UI

## Future Enhancements

- Integration with real weather APIs (OpenWeatherMap, WeatherAPI)
- Machine learning for personalized recommendations
- User authentication and profiles
- Database for persistent storage
- Advanced LTM with vector embeddings
- Multi-language support

## Support & Contact

For issues or questions regarding the Climate Wellness Agent, please refer to:
- Project documentation
- Code comments and docstrings
- API endpoint help at `/api/task-template`

## License

This is an academic project created for NUCES FAST - Fundamentals of SPM course.

## References

- PMBOK Guide - Project Management Institute
- Flask Documentation: https://flask.palletsprojects.com/
- LangGraph Documentation: https://langchain.com/
- JSON API Specification: https://jsonapi.org/

---

**Project Created**: November 2025
**Course**: Fundamentals of Software Project Management
**Institution**: NUCES FAST, Lahore
