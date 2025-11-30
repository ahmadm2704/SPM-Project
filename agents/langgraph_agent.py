"""
Reasoning-Based LangGraph Multi-Agent System for Climate Wellness
Uses LangGraph with conditional branching and tool-use for intelligent decision-making
"""

import logging
from typing import Dict, Any, Optional, Annotated
from datetime import datetime
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send
import json
from agents.llm_models import GeminiLLM
from agents.chroma_storage import ChromaStorage

logger = logging.getLogger(__name__)



class AgentState(dict):
    """State management for reasoning-based multi-agent workflow"""
    pass


class ClimateWellnessGraph:
    """
    Reasoning-based multi-agent system using LangGraph with:
    - Conditional branching based on weather risk assessment
    - Tool-use nodes that dynamically select appropriate agents
    - Reflection/loop nodes for iterative refinement
    - ChromaDB for intelligent data retrieval
    """
    
    def __init__(self):
        """Initialize the reasoning-based graph with Gemini AI and ChromaDB"""
        self.llm = GeminiLLM()
        self.storage = ChromaStorage()
        self.graph = None
        self._build_graph()
        logger.info("Reasoning-based ClimateWellnessGraph initialized")
    
    def _build_graph(self):
        """
        Build a reasoning-based StateGraph with conditional branching and tool selection.
        
        Node Flow:
        1. input_validation → classify_risk
        2. classify_risk → (conditional routing based on risk level)
           - high_risk → intensive_analysis
           - moderate_risk → standard_analysis
           - low_risk → basic_analysis
        3. All analysis paths → retrieve_similar_cases
        4. retrieve_similar_cases → tool_selector (decides which tools to use)
        5. tool_selector → (parallel execution of selected agents)
        6. All agents → reflection_loop (iterative refinement)
        7. reflection_loop → compile_report
        """
        workflow = StateGraph(dict)
        
        # Add nodes
        workflow.add_node("input_validation", self._input_validation_node)
        workflow.add_node("classify_risk", self._classify_risk_node)
        workflow.add_node("high_risk_analysis", self._high_risk_analysis_node)
        workflow.add_node("moderate_risk_analysis", self._moderate_risk_analysis_node)
        workflow.add_node("low_risk_analysis", self._low_risk_analysis_node)
        workflow.add_node("retrieve_similar_cases", self._retrieve_similar_cases_node)
        workflow.add_node("tool_selector", self._tool_selector_node)
        workflow.add_node("hydration_specialist", self._hydration_specialist_node)
        workflow.add_node("activity_optimizer", self._activity_optimizer_node)
        workflow.add_node("weather_analyst", self._weather_analyst_node)
        workflow.add_node("recommendation_synthesizer", self._recommendation_synthesizer_node)
        workflow.add_node("reflection_loop", self._reflection_loop_node)
        workflow.add_node("compile_report", self._compile_report_node)
        
        # Define edges with conditional routing
        workflow.add_edge(START, "input_validation")
        workflow.add_edge("input_validation", "classify_risk")
        
        # Conditional branching based on risk level
        workflow.add_conditional_edges(
            "classify_risk",
            self._route_by_risk_level,
            {
                "high_risk": "high_risk_analysis",
                "moderate_risk": "moderate_risk_analysis",
                "low_risk": "low_risk_analysis"
            }
        )
        
        # All paths converge to retrieve similar cases
        workflow.add_edge("high_risk_analysis", "retrieve_similar_cases")
        workflow.add_edge("moderate_risk_analysis", "retrieve_similar_cases")
        workflow.add_edge("low_risk_analysis", "retrieve_similar_cases")
        
        # Tool selection based on context
        workflow.add_edge("retrieve_similar_cases", "tool_selector")
        
        # Tool selector routes to appropriate specialists
        workflow.add_conditional_edges(
            "tool_selector",
            self._route_to_specialists,
            {
                "hydration": "hydration_specialist",
                "activity": "activity_optimizer",
                "weather": "weather_analyst",
                "all": "recommendation_synthesizer"
            }
        )
        
        # Specialists converge to synthesizer
        workflow.add_edge("hydration_specialist", "recommendation_synthesizer")
        workflow.add_edge("activity_optimizer", "recommendation_synthesizer")
        workflow.add_edge("weather_analyst", "recommendation_synthesizer")
        
        # Reflection loop for refinement
        workflow.add_edge("recommendation_synthesizer", "reflection_loop")
        
        # Conditional loop: continue refining or finalize
        workflow.add_conditional_edges(
            "reflection_loop",
            self._should_continue_refining,
            {
                "refine": "recommendation_synthesizer",
                "finalize": "compile_report"
            }
        )
        
        # Final report compilation
        workflow.add_edge("compile_report", END)
        
        # Compile the graph
        self.graph = workflow.compile()
        logger.info("Reasoning-based graph compiled with conditional routing")
    
    def _input_validation_node(self, state: AgentState) -> AgentState:
        """Validate and structure input data"""
        try:
            state["validated"] = True
            state["timestamp"] = datetime.utcnow().isoformat()
            
            # Extract and validate fields
            location = state.get("location", "unknown")
            temperature = state.get("temperature", 20)
            activity_level = state.get("activity_level", "moderate")
            
            state["location"] = location
            state["temperature"] = float(temperature)
            state["activity_level"] = activity_level
            
            logger.info(f"Input validated: {location}, {temperature}°C, {activity_level}")
            return state
        except Exception as e:
            logger.error(f"Input validation failed: {e}")
            state["error"] = str(e)
            return state
    
    def _classify_risk_node(self, state: AgentState) -> AgentState:
        """
        Classify weather risk level using Gemini reasoning.
        Returns: high_risk, moderate_risk, or low_risk
        """
        try:
            temperature = state.get("temperature", 20)
            location = state.get("location", "unknown")
            
            prompt = f"""Classify the risk level for outdoor activities in {location} at {temperature}°C.
            Consider temperature extremes, humidity, UV index, and other factors.
            Reply with ONLY one word: high_risk, moderate_risk, or low_risk
            Example: high_risk"""
            
            response = self.llm.model.generate_content(prompt)
            risk_level = response.text.strip().lower()
            
            # Validate response
            if risk_level not in ["high_risk", "moderate_risk", "low_risk"]:
                risk_level = "moderate_risk"  # Default if unclear
            
            state["risk_level"] = risk_level
            state["risk_assessment"] = response.text
            logger.info(f"Risk classified as: {risk_level}")
            return state
        except Exception as e:
            logger.error(f"Risk classification failed: {e}")
            state["risk_level"] = "moderate_risk"
            return state
    
    def _high_risk_analysis_node(self, state: AgentState) -> AgentState:
        """Deep analysis for high-risk weather conditions"""
        try:
            prompt = f"""For high-risk conditions in {state.get('location')} at {state.get('temperature')}°C:
            Analyze extreme temperature effects, dehydration risks, heat/cold stress indicators.
            Provide detailed warnings and critical care measures."""
            
            response = self.llm.model.generate_content(prompt)
            state["high_risk_analysis"] = response.text
            logger.info("High-risk analysis completed")
            return state
        except Exception as e:
            logger.error(f"High-risk analysis failed: {e}")
            return state
    
    def _moderate_risk_analysis_node(self, state: AgentState) -> AgentState:
        """Standard analysis for moderate conditions"""
        try:
            prompt = f"""For moderate conditions in {state.get('location')} at {state.get('temperature')}°C:
            Provide balanced recommendations for safe outdoor activity."""
            
            response = self.llm.model.generate_content(prompt)
            state["moderate_risk_analysis"] = response.text
            logger.info("Moderate-risk analysis completed")
            return state
        except Exception as e:
            logger.error(f"Moderate-risk analysis failed: {e}")
            return state
    
    def _low_risk_analysis_node(self, state: AgentState) -> AgentState:
        """Quick analysis for favorable conditions"""
        try:
            prompt = f"""For favorable conditions in {state.get('location')} at {state.get('temperature')}°C:
            Recommend optimal activity times and general wellness tips."""
            
            response = self.llm.model.generate_content(prompt)
            state["low_risk_analysis"] = response.text
            logger.info("Low-risk analysis completed")
            return state
        except Exception as e:
            logger.error(f"Low-risk analysis failed: {e}")
            return state
    
    def _retrieve_similar_cases_node(self, state: AgentState) -> AgentState:
        """Retrieve similar cases from ChromaDB for context"""
        try:
            location = state.get("location", "unknown")
            temperature = state.get("temperature", 20)
            
            # Search similar profiles and recommendations
            similar_profiles = self.storage.search_similar_profiles(location, temperature)
            similar_recommendations = self.storage.search_recommendations(
                f"{location} {temperature} degrees activity"
            )
            
            state["similar_profiles"] = similar_profiles
            state["similar_recommendations"] = similar_recommendations
            logger.info(f"Retrieved {len(similar_profiles)} similar profiles")
            return state
        except Exception as e:
            logger.error(f"Failed to retrieve similar cases: {e}")
            state["similar_profiles"] = []
            state["similar_recommendations"] = []
            return state
    
    def _tool_selector_node(self, state: AgentState) -> AgentState:
        """
        Intelligently select which specialist tools to use based on state.
        Reasoning-based decision making.
        """
        try:
            risk_level = state.get("risk_level", "moderate_risk")
            activity_level = state.get("activity_level", "moderate")
            temperature = state.get("temperature", 20)
            
            # Decide which specialists to invoke
            tools = []
            
            if abs(temperature) > 25:  # Extreme temperature
                tools.append("hydration")  # Always check hydration
            
            if activity_level in ["high", "vigorous"]:
                tools.append("activity")
            
            if risk_level == "high_risk":
                tools.extend(["hydration", "weather", "activity"])
            elif risk_level == "moderate_risk":
                tools.extend(["hydration", "activity"])
            else:
                tools.append("activity")
            
            # Deduplicate
            tools = list(set(tools))
            
            state["selected_tools"] = tools
            state["next_step"] = "all" if len(tools) > 1 else tools[0] if tools else "all"
            logger.info(f"Selected tools: {tools}")
            return state
        except Exception as e:
            logger.error(f"Tool selection failed: {e}")
            state["selected_tools"] = ["hydration", "activity", "weather"]
            state["next_step"] = "all"
            return state
    
    def _hydration_specialist_node(self, state: AgentState) -> AgentState:
        """Specialist agent for hydration analysis"""
        try:
            prompt = f"""Analyze hydration needs for activity in {state.get('location')} at {state.get('temperature')}°C.
            Consider: temperature, activity level {state.get('activity_level')}, duration.
            Provide specific ml/hour recommendations."""
            
            response = self.llm.model.generate_content(prompt)
            state["hydration_analysis"] = response.text
            logger.info("Hydration specialist analysis completed")
            return state
        except Exception as e:
            logger.error(f"Hydration analysis failed: {e}")
            return state
    
    def _activity_optimizer_node(self, state: AgentState) -> AgentState:
        """Specialist agent for activity optimization"""
        try:
            prompt = f"""Optimize activity schedule for {state.get('location')} at {state.get('temperature')}°C.
            Suggest best times, duration, intensity, and precautions."""
            
            response = self.llm.model.generate_content(prompt)
            state["activity_optimization"] = response.text
            logger.info("Activity optimizer analysis completed")
            return state
        except Exception as e:
            logger.error(f"Activity optimization failed: {e}")
            return state
    
    def _weather_analyst_node(self, state: AgentState) -> AgentState:
        """Specialist agent for weather analysis"""
        try:
            prompt = f"""Analyze weather risks and patterns for {state.get('location')} at {state.get('temperature')}°C.
            Include: temperature effects, UV exposure, humidity impact, extreme weather warnings."""
            
            response = self.llm.model.generate_content(prompt)
            state["weather_analysis"] = response.text
            logger.info("Weather analyst analysis completed")
            return state
        except Exception as e:
            logger.error(f"Weather analysis failed: {e}")
            return state
    
    def _recommendation_synthesizer_node(self, state: AgentState) -> AgentState:
        """Synthesize all specialist recommendations into coherent advice"""
        try:
            # Gather all analyses
            analyses = [
                state.get("hydration_analysis", ""),
                state.get("activity_optimization", ""),
                state.get("weather_analysis", "")
            ]
            
            combined_analysis = "\n".join([a for a in analyses if a])
            
            prompt = f"""Synthesize these expert analyses into a coherent wellness recommendation:
            {combined_analysis}
            
            Provide a unified, actionable recommendation."""
            
            response = self.llm.model.generate_content(prompt)
            state["synthesized_recommendation"] = response.text
            logger.info("Recommendations synthesized")
            return state
        except Exception as e:
            logger.error(f"Synthesis failed: {e}")
            return state
    
    def _reflection_loop_node(self, state: AgentState) -> AgentState:
        """
        Reflection node for iterative refinement.
        Evaluates if recommendations are sufficient or need improvement.
        """
        try:
            recommendation = state.get("synthesized_recommendation", "")
            
            # Use Gemini to evaluate quality
            prompt = f"""Evaluate this wellness recommendation for completeness and safety:
            {recommendation}
            
            Reply with ONLY: adequate or needs_refinement"""
            
            response = self.llm.model.generate_content(prompt)
            evaluation = response.text.strip().lower()
            
            state["evaluation"] = evaluation
            state["refinement_iterations"] = state.get("refinement_iterations", 0) + 1
            
            # Decide whether to refine
            if "refinement" in evaluation and state["refinement_iterations"] < 2:
                state["should_refine"] = True
            else:
                state["should_refine"] = False
            
            logger.info(f"Reflection: {evaluation} (iteration {state['refinement_iterations']})")
            return state
        except Exception as e:
            logger.error(f"Reflection failed: {e}")
            state["should_refine"] = False
            return state
    
    def _compile_report_node(self, state: AgentState) -> AgentState:
        """Compile final comprehensive wellness report"""
        try:
            report = {
                "timestamp": state.get("timestamp"),
                "location": state.get("location"),
                "temperature": state.get("temperature"),
                "risk_level": state.get("risk_level"),
                "recommendations": state.get("synthesized_recommendation"),
                "hydration_plan": state.get("hydration_analysis"),
                "activity_schedule": state.get("activity_optimization"),
                "weather_analysis": state.get("weather_analysis"),
                "similar_cases": len(state.get("similar_profiles", [])),
                "refinement_rounds": state.get("refinement_iterations", 0)
            }
            
            # Save to ChromaDB
            analysis_id = f"{state.get('location')}_{datetime.utcnow().timestamp()}"
            self.storage.save_analysis(
                analysis_id,
                report,
                state.get("location"),
                state.get("temperature")
            )
            
            state["report"] = report
            state["status"] = "success"
            logger.info("Final report compiled and saved to ChromaDB")
            return state
        except Exception as e:
            logger.error(f"Report compilation failed: {e}")
            state["status"] = "error"
            state["error"] = str(e)
            return state
    
    # Conditional routing functions
    def _route_by_risk_level(self, state: AgentState) -> str:
        """Route to appropriate analysis based on risk level"""
        return state.get("risk_level", "moderate_risk")
    
    def _route_to_specialists(self, state: AgentState) -> str:
        """Route to specialist nodes based on selected tools"""
        return state.get("next_step", "all")
    
    def _should_continue_refining(self, state: AgentState) -> str:
        """Decide whether to refine recommendations further"""
        return "refine" if state.get("should_refine") else "finalize"
    
    def process_wellness_request(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the reasoning-based graph with the given request.
        
        Args:
            request_data: User request with location, temperature, activity, etc.
        
        Returns:
            Comprehensive wellness report from the graph
        """
        try:
            # Initialize state
            state = AgentState(request_data)
            state["refinement_iterations"] = 0
            
            # Execute the compiled graph
            final_state = self.graph.invoke(state)
            
            return {
                "status": final_state.get("status", "success"),
                "report": final_state.get("report", {}),
                "reasoning_steps": {
                    "risk_classification": final_state.get("risk_level"),
                    "tools_used": final_state.get("selected_tools"),
                    "refinement_rounds": final_state.get("refinement_iterations")
                }
            }
        except Exception as e:
            logger.error(f"Graph execution failed: {e}")
            return {
                "status": "error",
                "error": str(e),
                "report": {}
            }

