# Quick Start: Testing LangGraph + Gemini Integration

## Prerequisites

1. **Get Gemini API Key** (FREE)
   - Go to https://makersuite.google.com/app/apikey
   - Click "Create new API key"
   - Copy your key

2. **Create .env file**
   ```bash
   GEMINI_API_KEY=your_key_here
   FLASK_ENV=development
   FLASK_DEBUG=True
   FLASK_APP=app.py
   API_PORT=5000
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Start the Flask Server
```bash
python app.py
```

You should see:
```
✓ Worker agent initialized successfully
✓ LangGraph Climate Wellness Agent initialized successfully
✓ Gemini API connection successful
* Running on http://127.0.0.1:5000
```

### Open the Frontend
Navigate to: `http://localhost:5000`

## Testing the AI Features

### Test 1: Simple AI Recommendation
Go to the **⭐ Comprehensive Wellness Report** section:
- Location: Dubai
- Activity Level: Moderate
- Temperature: 38
- Duration: 60 min
- Intensity: High
- Activity Type: running

Click "Generate Complete Report" → See AI-powered recommendations!

### Test 2: Direct Gemini API (Terminal)

**Get AI Recommendations:**
```bash
curl -X POST http://localhost:5000/api/ai-recommendations \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Dubai",
    "temperature": 38,
    "activity_level": "moderate",
    "activity_duration_mins": 60
  }' | python -m json.tool
```

**Analyze Weather with AI:**
```bash
curl -X POST http://localhost:5000/api/ai-weather-analysis \
  -H "Content-Type: application/json" \
  -d '{
    "location": "London",
    "temperature": 12,
    "humidity": 75,
    "conditions": "Rainy",
    "uv_index": 2.5
  }' | python -m json.tool
```

**Full LangGraph Workflow:**
```bash
curl -X POST http://localhost:5000/api/langgraph-wellness-report \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Tokyo",
    "temperature": 28,
    "activity_level": "moderate",
    "activity_duration_mins": 60,
    "activity_intensity": "moderate",
    "activity_type": "outdoor_exercise",
    "health_conditions": [],
    "humidity": 60
  }' | python -m json.tool
```

## Understanding the Responses

### AI Recommendation Response
```json
{
  "status": "success",
  "location": "Dubai",
  "recommendations": "Based on the hot and dry conditions in Dubai...",
  "temperature": 38,
  "activity_level": "moderate",
  "timestamp": "2025-11-24T..."
}
```

### LangGraph Workflow Response
```json
{
  "status": "success",
  "results": {
    "hydration_assessment": {
      "status": "success",
      "hydration_plan": "AI analysis of hydration needs...",
      "conditions": {...}
    },
    "wellness_recommendations": {
      "status": "success",
      "recommendations": "Personalized wellness advice...",
      "timestamp": "..."
    },
    "weather_analysis": {
      "status": "success",
      "analysis": "Weather risk assessment...",
      "weather_data": {...}
    },
    "activity_optimization": {
      "status": "success",
      "optimized_schedule": "Activity timing recommendations...",
      "conditions": {...}
    },
    "workflow_messages": [...]
  },
  "timestamp": "..."
}
```

## What's Different from the Original?

| Feature | Original | New (AI-Powered) |
|---------|----------|------------------|
| Recommendations | Rule-based, hardcoded | AI-generated, context-aware |
| Analysis | Simple data checks | Deep AI analysis |
| Hydration | Mathematical formula | AI assessment + formula |
| Activity Schedule | Time-based rules | AI-optimized with safety |
| Flexibility | Limited | Highly customizable |
| Accuracy | Good for standard cases | Excellent across all scenarios |

## Expected Output Examples

### For Dubai (38°C, High Activity)
**AI Recommendation:**
```
"Based on the hot and dry conditions in Dubai with high-intensity activity, 
I recommend:
1. Hydration: 1.2-1.5 liters per hour with electrolytes
2. Timing: Exercise only between 5-7 AM or after 7 PM
3. Clothing: Light, loose-fitting, light-colored athletic wear
4. Sun Protection: SPF 50+ sunscreen, hat, and sunglasses
5. Precautions: High risk of heat exhaustion - take frequent breaks..."
```

### For London (12°C, Moderate Activity)
**AI Recommendation:**
```
"For cool, rainy conditions in London:
1. Hydration: Regular water intake, 500ml per hour
2. Timing: Any time is suitable for moderate activity
3. Clothing: Waterproof jacket, warm layers
4. Sun Protection: SPF 30+ (even on cloudy days)
5. Benefits: Excellent conditions for steady-state cardio..."
```

## Troubleshooting

### Error: "GEMINI_API_KEY not found"
**Solution:**
1. Check your `.env` file has the key
2. Restart Flask server
3. Use absolute path: `export GEMINI_API_KEY=your_key`

### Error: "LangGraph agent not initialized"
**Solution:**
```bash
pip install --upgrade langgraph langchain
python app.py
```

### Gemini API Rate Limit Exceeded
**Solution:**
- Wait 60 seconds between requests
- Use free tier responsibly
- No payment needed for testing

### Frontend Not Showing Results
**Solution:**
1. Open browser DevTools (F12)
2. Check Console tab for errors
3. Check Network tab for API response
4. Verify Gemini API key is active

## Production Deployment Tips

1. **Use Environment Variables** - Never hardcode API keys
2. **Add Rate Limiting** - Protect your API quota
3. **Cache Responses** - Use LTM for identical requests
4. **Error Handling** - Graceful fallback if API fails
5. **Logging** - Track all requests and responses
6. **HTTPS** - Use SSL for production
7. **CORS** - Restrict to your domain

## Next Steps

1. **Test all location pairs** - Try different cities and temperatures
2. **Export results to JSON** - Click "Export JSON" button
3. **Check browser console** - See what data is being sent/received
4. **Modify prompts** - Customize AI behavior in `llm_models.py`
5. **Add more features** - Use the LangGraph nodes as building blocks

## Need Help?

Check the logs in Flask console for detailed error messages:
```bash
# In terminal where Flask is running, you'll see:
[2025-11-24 10:30:45] INFO: Processing LangGraph wellness request for London
[2025-11-24 10:30:47] INFO: Wellness recommendations generated via Gemini AI
[2025-11-24 10:30:48] INFO: Final wellness report compiled
```

---

**Ready to test?** Start the server and visit http://localhost:5000

🚀 Happy Testing!
