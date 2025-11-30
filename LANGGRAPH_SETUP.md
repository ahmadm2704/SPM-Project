# LangGraph Agent System Setup Guide

## Overview

Your Climate Wellness Agent now has a complete multi-agent system using:
- ✅ **LangGraph** - For agent orchestration and workflow management
- ✅ **Gemini AI** - For intelligent, context-aware recommendations (Free API)
- ✅ **Flask** - Backend API server
- ✅ **HTML/CSS/JavaScript** - Professional frontend UI

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (HTML/CSS/JS)                   │
│  - Professional responsive UI with forms and dashboards     │
│  - Real-time result display and JSON export                │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   Flask Backend (app.py)                    │
│  - REST API endpoints for all functionality                 │
│  - Request validation and response formatting              │
│  - Integration with agents                                  │
└────┬──────────────────────┬──────────────────────┬──────────┘
     │                      │                      │
     ▼                      ▼                      ▼
┌────────────────┐  ┌──────────────────┐  ┌──────────────┐
│  LangGraph     │  │  Gemini AI LLM  │  │  Database/  │
│  Agent         │  │  (Free API)     │  │  LTM         │
└────────────────┘  └──────────────────┘  └──────────────┘
     │                      │
     └──────────┬───────────┘
                ▼
    ┌──────────────────────────┐
    │  AI-Powered Analysis     │
    │  - Recommendations       │
    │  - Weather Analysis      │
    │  - Hydration Assessment  │
    │  - Activity Optimization │
    └──────────────────────────┘
```

## Getting Started

### Step 1: Get Gemini API Key (Free)

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create new API key"
3. Copy your API key

### Step 2: Configure Environment

Create a `.env` file in your project root:

```bash
# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_APP=app.py

# API Configuration
API_PORT=5000
API_HOST=0.0.0.0

# Gemini API Key (from Step 1)
GEMINI_API_KEY=your_api_key_here
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

The app will be available at `http://localhost:5000`

## Key Components

### 1. LangGraph Agent System (`agents/langgraph_agent.py`)

**Purpose:** Orchestrates the multi-agent workflow for wellness analysis

**Workflow:**
```
Input → Fetch Weather → Assess Hydration → Generate Recommendations
  ↓        ↓              ↓                  ↓
Validate  Get Data      AI Analysis        AI Analysis
  ↓        ↓              ↓                  ↓
Process   Enrich        Analyze            Create
         Weather        Hydration         Recommendations
                         Needs
                          ↓
                    Analyze Weather → Optimize Activity → Compile Report
```

**7 Processing Nodes:**
1. **process_input_node** - Validates and structures user input
2. **fetch_weather_node** - Retrieves weather data for location
3. **assess_hydration_node** - Uses Gemini AI to calculate hydration needs
4. **generate_recommendations_node** - AI-powered wellness recommendations
5. **analyze_weather_node** - AI analysis of health risks from weather
6. **optimize_activity_node** - AI optimization of activity schedule
7. **compile_report_node** - Creates final comprehensive report

### 2. Gemini AI Integration (`agents/llm_models.py`)

**Purpose:** Provides intelligent AI-powered analysis and recommendations

**Core Methods:**

```python
# 1. Generate Wellness Recommendations
result = gemini_llm.generate_recommendations(
    location="London",
    temperature=15,
    activity_level="moderate",
    activity_duration=60,
    health_conditions=[]
)

# 2. Analyze Weather Conditions
analysis = gemini_llm.analyze_weather_conditions(
    location="London",
    temperature=15,
    humidity=75,
    conditions="Rainy",
    uv_index=2.5
)

# 3. Optimize Activity Schedule
schedule = gemini_llm.optimize_activity_schedule(
    location="London",
    activity_type="outdoor_exercise",
    activity_duration=60,
    temperature=15,
    uv_index=2.5
)

# 4. Assess Hydration Needs
hydration = gemini_llm.assess_hydration_needs(
    temperature=15,
    activity_duration=60,
    activity_intensity="moderate",
    humidity=75
)
```

**Features:**
- ✅ Free Gemini API (no charge)
- ✅ Context-aware AI responses
- ✅ Structured prompt engineering
- ✅ Error handling and fallbacks
- ✅ Response validation

### 3. Flask API Endpoints

#### Original Endpoints (still available)
- `POST /api/recommendations` - Traditional recommendations
- `POST /api/analyze-weather` - Weather analysis
- `POST /api/hydration-check` - Hydration calculation
- `POST /api/schedule-activity` - Activity scheduling
- `POST /api/comprehensive-wellness-report` - Combined report

#### New AI-Powered Endpoints

**LangGraph Comprehensive Wellness Report**
```bash
POST /api/langgraph-wellness-report

Request:
{
  "location": "London",
  "temperature": 15,
  "activity_level": "moderate",
  "activity_duration_mins": 60,
  "activity_intensity": "moderate",
  "activity_type": "outdoor_exercise",
  "health_conditions": [],
  "humidity": 75
}

Response:
{
  "status": "success",
  "results": {
    "hydration_assessment": {...},
    "wellness_recommendations": {...},
    "weather_analysis": {...},
    "activity_optimization": {...},
    "workflow_messages": [...]
  },
  "timestamp": "2025-11-24T..."
}
```

**Direct Gemini Recommendations**
```bash
POST /api/ai-recommendations

Request:
{
  "location": "London",
  "temperature": 15,
  "activity_level": "moderate",
  "activity_duration_mins": 60,
  "health_conditions": []
}

Response:
{
  "status": "success",
  "location": "London",
  "recommendations": "AI-generated wellness recommendations...",
  "timestamp": "2025-11-24T..."
}
```

**Weather Analysis with AI**
```bash
POST /api/ai-weather-analysis

Request:
{
  "location": "London",
  "temperature": 15,
  "humidity": 75,
  "conditions": "Rainy",
  "uv_index": 2.5
}

Response:
{
  "status": "success",
  "location": "London",
  "analysis": "Comprehensive AI weather analysis...",
  "weather_data": {...},
  "timestamp": "2025-11-24T..."
}
```

## Testing the System

### Test 1: Basic AI Recommendations
```bash
curl -X POST http://localhost:5000/api/ai-recommendations \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Dubai",
    "temperature": 38,
    "activity_level": "moderate",
    "activity_duration_mins": 60,
    "health_conditions": []
  }'
```

### Test 2: LangGraph Workflow
```bash
curl -X POST http://localhost:5000/api/langgraph-wellness-report \
  -H "Content-Type: application/json" \
  -d '{
    "location": "London",
    "temperature": 12,
    "activity_level": "moderate",
    "activity_duration_mins": 60,
    "activity_intensity": "moderate",
    "activity_type": "running",
    "health_conditions": [],
    "humidity": 75
  }'
```

### Test 3: Weather Analysis with AI
```bash
curl -X POST http://localhost:5000/api/ai-weather-analysis \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Tokyo",
    "temperature": 28,
    "humidity": 60,
    "conditions": "Sunny",
    "uv_index": 6.5
  }'
```

## Features

### Frontend Features ✅
- Professional responsive UI design
- Real-time form validation
- Location autocomplete (15+ cities)
- JSON export functionality
- Collapsible report sections
- Beautiful animations and gradients
- Required field indicators
- Global location support (no hardcoded defaults)

### Backend Features ✅
- LangGraph multi-agent orchestration
- Gemini AI integration (Free API)
- Location-specific weather data (15+ cities)
- Temperature-sensitive recommendations
- Parallel task processing
- Long-Term Memory (LTM) caching
- Error handling and logging
- REST API with proper validation
- CORS support

### AI Features ✅
- **Context-Aware Recommendations** - Takes location, temperature, activity into account
- **Intelligent Analysis** - Weather risk assessment, health impact analysis
- **Personalized Schedules** - Optimized activity times based on conditions
- **Smart Hydration Plans** - Temperature and intensity-based calculations
- **Health Monitoring** - Condition-specific guidance

## Troubleshooting

### Gemini API Error: "API key not found"
- Make sure you set `GEMINI_API_KEY` in your `.env` file
- Restart the Flask server after adding the key

### LangGraph Not Initialized
- Check that all imports in `langgraph_agent.py` are correct
- Verify `langgraph` and `langchain` are installed: `pip install langgraph langchain`

### Frontend Not Receiving AI Responses
- Check browser console for errors (F12)
- Verify Gemini API key is active
- Check Flask server logs for API errors

### Slow AI Responses
- Gemini free API has rate limits
- Wait a few seconds between requests
- Check your internet connection

## Files Overview

| File | Purpose |
|------|---------|
| `agents/langgraph_agent.py` | LangGraph multi-agent orchestration system |
| `agents/llm_models.py` | Gemini AI integration and LLM wrapper |
| `app.py` | Flask backend with API endpoints |
| `templates/index.html` | Professional frontend UI |
| `static/script.js` | Frontend logic and API calls |
| `static/style.css` | UI styling and animations |
| `requirements.txt` | Python dependencies |
| `.env` | Environment configuration |

## Next Steps

1. **Customize AI Prompts** - Edit prompts in `llm_models.py` for specific use cases
2. **Add More Locations** - Extend weather data in `climate_wellness_worker.py`
3. **Integrate Real Weather API** - Replace mock data with actual weather service
4. **Add User Profiles** - Store preferences and health conditions
5. **Build Analytics** - Track recommendations and outcomes
6. **Mobile App** - Build native mobile frontend

## Support & Documentation

- **LangGraph Docs:** https://langchain-ai.github.io/langgraph/
- **Gemini API Docs:** https://ai.google.dev/
- **Flask Docs:** https://flask.palletsprojects.com/
- **Pydantic Docs:** https://docs.pydantic.dev/

## License

This project is open source and available under the MIT License.

---

**Status:** ✅ Ready for Development & Deployment

**Last Updated:** November 24, 2025
