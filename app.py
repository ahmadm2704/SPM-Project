from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import json
import logging
import os
import sys
from datetime import datetime
from dotenv import load_dotenv
from agents.workers.climate_wellness_worker import ClimateWellnessWorker
from agents.communication.models import MessageType
from agents.langgraph_agent import ClimateWellnessGraph
from agents.llm_models import GeminiLLM
from agents.chroma_storage import ChromaStorage

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)

# Initialize worker agent
try:
    worker = ClimateWellnessWorker(
        agent_id="climate_wellness_worker_001",
        ltm_path="./shared/LTM/climate_wellness"
    )
    logger.info("Worker agent initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize worker agent: {e}")
    worker = None

# Initialize ChromaDB storage
try:
    chroma_db = ChromaStorage(persist_dir="./shared/chroma_db")
    logger.info("ChromaDB initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize ChromaDB: {e}")
    chroma_db = None

# Initialize LangGraph-based agent (with reasoning and conditional branching)
try:
    langgraph_agent = ClimateWellnessGraph()
    logger.info("Reasoning-based LangGraph Climate Wellness Agent initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize LangGraph agent: {e}")
    langgraph_agent = None

# Test Gemini API connection (skip actual test to avoid timeouts)
try:
    gemini_llm = GeminiLLM()
    logger.info("Gemini API initialized (connection test skipped)")
except Exception as e:
    logger.error(f"Gemini API initialization failed: {e}")
    gemini_llm = None


# Routes
@app.route('/')
def index():
    """Serve the frontend."""
    return render_template('index.html')


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint for monitoring."""
    if worker is None:
        return jsonify({
            "status": "unhealthy",
            "message": "Worker agent not initialized"
        }), 500
    
    health_status = worker.get_health_status()
    return jsonify(health_status), 200


@app.route('/api/agent/info', methods=['GET'])
def agent_info():
    """Get agent information."""
    if worker is None:
        return jsonify({"error": "Worker not initialized"}), 500
    
    return jsonify({
        "agent_id": worker.agent_id,
        "agent_name": worker.agent_name,
        "capabilities": [
            "get_recommendations",
            "analyze_conditions",
            "hydration_alert",
            "activity_schedule"
        ],
        "version": "1.0.0",
        "status": "online"
    }), 200


@app.route('/api/process-task', methods=['POST'])
def process_task():
    """
    Process a task from supervisor.
    Expects JSON payload with task details.
    """
    if worker is None:
        return jsonify({"error": "Worker not initialized"}), 500
    
    try:
        task = request.get_json()
        
        if not task:
            return jsonify({"error": "No task provided"}), 400
        
        logger.info(f"Processing task: {task.get('name', 'unknown')}")
        
        # Process the task
        result = worker.process_task(task)
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error processing task: {str(e)}")
        return jsonify({
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }), 500


@app.route('/api/recommendations', methods=['POST'])
def get_recommendations():
    """
    Get wellness recommendations.
    
    Request body:
    {
        "location": "Lahore",
        "activity_level": "moderate",
        "health_conditions": []
    }
    """
    if worker is None:
        return jsonify({"error": "Worker not initialized"}), 500
    
    try:
        params = request.get_json()
        
        task = {
            "message_id": "api_request_" + str(datetime.utcnow().timestamp()),
            "name": "get_recommendations",
            "type": "get_recommendations",
            "parameters": params
        }
        
        result = worker.process_task(task)
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error getting recommendations: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/analyze-weather', methods=['POST'])
def analyze_weather():
    """
    Analyze weather conditions.
    
    Request body:
    {
        "location": "Lahore"
    }
    """
    if worker is None:
        return jsonify({"error": "Worker not initialized"}), 500
    
    try:
        params = request.get_json()
        
        task = {
            "message_id": "api_request_" + str(datetime.utcnow().timestamp()),
            "name": "analyze_conditions",
            "type": "analyze_conditions",
            "parameters": params
        }
        
        result = worker.process_task(task)
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error analyzing weather: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/hydration-check', methods=['POST'])
def hydration_check():
    """
    Check hydration needs.
    
    Request body:
    {
        "temperature": 30,
        "activity_duration_mins": 60,
        "activity_intensity": "moderate"
    }
    """
    if worker is None:
        return jsonify({"error": "Worker not initialized"}), 500
    
    try:
        params = request.get_json()
        
        task = {
            "message_id": "api_request_" + str(datetime.utcnow().timestamp()),
            "name": "hydration_alert",
            "type": "hydration_alert",
            "parameters": params
        }
        
        result = worker.process_task(task)
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error checking hydration: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/schedule-activity', methods=['POST'])
def schedule_activity():
    """
    Schedule outdoor activities.
    
    Request body:
    {
        "location": "Lahore",
        "activity_type": "outdoor_exercise"
    }
    """
    if worker is None:
        return jsonify({"error": "Worker not initialized"}), 500
    
    try:
        params = request.get_json()
        
        task = {
            "message_id": "api_request_" + str(datetime.utcnow().timestamp()),
            "name": "activity_schedule",
            "type": "activity_schedule",
            "parameters": params
        }
        
        result = worker.process_task(task)
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error scheduling activity: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/comprehensive-wellness-report', methods=['POST'])
def comprehensive_wellness_report():
    """
    Get comprehensive wellness report with all data in one request.
    Combines recommendations, weather analysis, hydration check, and activity scheduling.
    
    Request body:
    {
        "location": "Lahore",
        "activity_level": "moderate",
        "temperature": 28,
        "activity_duration_mins": 60,
        "activity_intensity": "moderate",
        "activity_type": "outdoor_exercise",
        "health_conditions": []
    }
    """
    if worker is None:
        return jsonify({"error": "Worker not initialized"}), 500
    
    try:
        params = request.get_json()
        location = params.get("location", "Lahore")
        activity_level = params.get("activity_level", "moderate")
        temperature = params.get("temperature", 28)
        activity_duration_mins = params.get("activity_duration_mins", 60)
        activity_intensity = params.get("activity_intensity", "moderate")
        activity_type = params.get("activity_type", "outdoor_exercise")
        health_conditions = params.get("health_conditions", [])
        
        logger.info(f"Processing comprehensive wellness report for {location}")
        
        # Gather all data in parallel
        report_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "location": location,
            "sections": {}
        }
        
        # 1. Get Recommendations
        try:
            recommendations_task = {
                "message_id": "api_request_" + str(datetime.utcnow().timestamp()),
                "name": "get_recommendations",
                "type": "get_recommendations",
                "parameters": {
                    "location": location,
                    "activity_level": activity_level,
                    "health_conditions": health_conditions
                }
            }
            recs_result = worker.process_task(recommendations_task)
            report_data["sections"]["recommendations"] = recs_result
        except Exception as e:
            logger.warning(f"Error getting recommendations: {str(e)}")
            report_data["sections"]["recommendations"] = {"error": str(e)}
        
        # 2. Analyze Weather
        try:
            weather_task = {
                "message_id": "api_request_" + str(datetime.utcnow().timestamp()),
                "name": "analyze_conditions",
                "type": "analyze_conditions",
                "parameters": {"location": location}
            }
            weather_result = worker.process_task(weather_task)
            report_data["sections"]["weather"] = weather_result
        except Exception as e:
            logger.warning(f"Error analyzing weather: {str(e)}")
            report_data["sections"]["weather"] = {"error": str(e)}
        
        # 3. Check Hydration
        try:
            hydration_task = {
                "message_id": "api_request_" + str(datetime.utcnow().timestamp()),
                "name": "hydration_alert",
                "type": "hydration_alert",
                "parameters": {
                    "location": location,
                    "temperature": temperature,
                    "activity_duration_mins": activity_duration_mins,
                    "activity_intensity": activity_intensity
                }
            }
            hydration_result = worker.process_task(hydration_task)
            report_data["sections"]["hydration"] = hydration_result
        except Exception as e:
            logger.warning(f"Error checking hydration: {str(e)}")
            report_data["sections"]["hydration"] = {"error": str(e)}
        
        # 4. Schedule Activity
        try:
            activity_task = {
                "message_id": "api_request_" + str(datetime.utcnow().timestamp()),
                "name": "activity_schedule",
                "type": "activity_schedule",
                "parameters": {
                    "location": location,
                    "temperature": temperature,
                    "activity_type": activity_type
                }
            }
            activity_result = worker.process_task(activity_task)
            report_data["sections"]["activity"] = activity_result
        except Exception as e:
            logger.warning(f"Error scheduling activity: {str(e)}")
            report_data["sections"]["activity"] = {"error": str(e)}
        
        return jsonify({
            "status": "success",
            "results": report_data
        }), 200
    
    except Exception as e:
        logger.error(f"Error in comprehensive wellness report: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/langgraph-wellness-report', methods=['POST'])
def langgraph_wellness_report():
    """
    Get comprehensive wellness report using reasoning-based LangGraph agent with Gemini AI.
    Uses conditional branching, tool-selection, and reflection loops for intelligent reasoning.
    Results are stored in ChromaDB for semantic search and retrieval.
    
    Request body:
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
    """
    if langgraph_agent is None:
        return jsonify({
            "status": "error",
            "message": "LangGraph agent not initialized"
        }), 500
    
    try:
        params = request.get_json()
        
        logger.info(f"Processing reasoning-based LangGraph wellness request for {params.get('location', 'Unknown')}")
        
        # Process through reasoning-based LangGraph agent
        result = langgraph_agent.process_wellness_request(params)
        
        return jsonify({
            "status": result.get("status", "success"),
            "report": result.get("report", {}),
            "reasoning_steps": result.get("reasoning_steps", {}),
            "timestamp": datetime.utcnow().isoformat()
        }), 200
    
    except Exception as e:
        logger.error(f"Error in LangGraph wellness report: {str(e)}")
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }), 500


@app.route('/api/ai-recommendations', methods=['POST'])
def ai_recommendations():
    """
    Get AI-powered wellness recommendations using Gemini directly.
    
    Request body:
    {
        "location": "London",
        "temperature": 15,
        "activity_level": "moderate",
        "activity_duration_mins": 60,
        "health_conditions": []
    }
    """
    if gemini_llm is None:
        return jsonify({
            "status": "error",
            "message": "Gemini API not initialized"
        }), 500
    
    try:
        params = request.get_json()
        location = params.get("location", "Unknown")
        
        logger.info(f"Generating AI recommendations for {location}")
        
        result = gemini_llm.generate_recommendations(
            location=params.get("location", "Unknown"),
            temperature=params.get("temperature", 25),
            activity_level=params.get("activity_level", "moderate"),
            activity_duration=params.get("activity_duration_mins", 60),
            health_conditions=params.get("health_conditions", [])
        )
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error generating AI recommendations: {str(e)}")
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }), 500


@app.route('/api/ai-weather-analysis', methods=['POST'])
def ai_weather_analysis():
    """
    Get AI-powered weather analysis using Gemini.
    
    Request body:
    {
        "location": "London",
        "temperature": 15,
        "humidity": 75,
        "conditions": "Rainy",
        "uv_index": 2.5
    }
    """
    if gemini_llm is None:
        return jsonify({
            "status": "error",
            "message": "Gemini API not initialized"
        }), 500
    
    try:
        params = request.get_json()
        location = params.get("location", "Unknown")
        
        logger.info(f"Analyzing weather for {location} using AI")
        
        result = gemini_llm.analyze_weather_conditions(
            location=location,
            temperature=params.get("temperature", 25),
            humidity=params.get("humidity", 50),
            conditions=params.get("conditions", "Clear"),
            uv_index=params.get("uv_index", 5)
        )
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error analyzing weather with AI: {str(e)}")
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }), 500


@app.route('/api/ltm-stats', methods=['GET'])
def ltm_stats():

    """Get long-term memory statistics."""
    if worker is None:
        return jsonify({"error": "Worker not initialized"}), 500
    
    try:
        ltm_path = worker.ltm_path
        files = os.listdir(ltm_path) if os.path.exists(ltm_path) else []
        total_size = sum(
            os.path.getsize(os.path.join(ltm_path, f))
            for f in files
            if os.path.isfile(os.path.join(ltm_path, f))
        )
        
        return jsonify({
            "ltm_path": ltm_path,
            "cached_items": len(files),
            "total_size_kb": round(total_size / 1024, 2),
            "timestamp": datetime.utcnow().isoformat()
        }), 200
    
    except Exception as e:
        logger.error(f"Error getting LTM stats: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/task-template', methods=['GET'])
def task_template():
    """Get task template for supervisor communication."""
    template = {
        "message_id": "example_uuid_here",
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
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    return jsonify(template), 200


@app.route('/api/test-sample', methods=['GET'])
def test_sample():
    """Test with sample data."""
    if worker is None:
        return jsonify({"error": "Worker not initialized"}), 500
    
    try:
        sample_task = {
            "message_id": "test_001",
            "name": "get_recommendations",
            "type": "get_recommendations",
            "parameters": {
                "location": "Lahore",
                "activity_level": "moderate",
                "health_conditions": []
            }
        }
        
        result = worker.process_task(sample_task)
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error in test sample: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/chroma-stats', methods=['GET'])
def chroma_stats():
    """
    Get ChromaDB storage statistics.
    Returns counts of stored wellness profiles, recommendations, and analyses.
    """
    if chroma_db is None:
        return jsonify({
            "status": "error",
            "message": "ChromaDB not initialized"
        }), 500
    
    try:
        stats = chroma_db.get_storage_stats()
        return jsonify({
            "status": "success",
            "storage_stats": stats,
            "timestamp": datetime.utcnow().isoformat()
        }), 200
    except Exception as e:
        logger.error(f"Error getting ChromaDB stats: {e}")
        return jsonify({
            "status": "error",
            "error": str(e)
        }), 500


@app.route('/api/search-recommendations', methods=['POST'])
def search_recommendations():
    """
    Search for similar wellness recommendations using semantic search.
    
    Request body:
    {
        "query": "hydration in hot weather"
    }
    """
    if chroma_db is None:
        return jsonify({
            "status": "error",
            "message": "ChromaDB not initialized"
        }), 500
    
    try:
        params = request.get_json()
        query = params.get("query", "")
        
        if not query:
            return jsonify({
                "status": "error",
                "message": "Query parameter required"
            }), 400
        
        recommendations = chroma_db.search_recommendations(query, limit=5)
        
        return jsonify({
            "status": "success",
            "recommendations": recommendations,
            "count": len(recommendations),
            "timestamp": datetime.utcnow().isoformat()
        }), 200
    except Exception as e:
        logger.error(f"Error searching recommendations: {e}")
        return jsonify({
            "status": "error",
            "error": str(e)
        }), 500


@app.route('/api/location-history', methods=['GET'])
def location_history():
    """
    Get analysis history for a specific location.
    
    Query params:
    {
        "location": "London",
        "limit": 10
    }
    """
    if chroma_db is None:
        return jsonify({
            "status": "error",
            "message": "ChromaDB not initialized"
        }), 500
    
    try:
        location = request.args.get("location", "")
        limit = int(request.args.get("limit", 10))
        
        if not location:
            return jsonify({
                "status": "error",
                "message": "Location parameter required"
            }), 400
        
        history = chroma_db.get_location_history(location, limit=limit)
        
        return jsonify({
            "status": "success",
            "location": location,
            "history": history,
            "count": len(history),
            "timestamp": datetime.utcnow().isoformat()
        }), 200
    except Exception as e:
        logger.error(f"Error getting location history: {e}")
        return jsonify({
            "status": "error",
            "error": str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    logger.error(f"Internal server error: {error}")
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    logger.info("Starting Climate Wellness Worker Agent API")
    app.run(debug=True, host='0.0.0.0', port=5000)
