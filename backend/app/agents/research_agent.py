"""Research Agent - Multi-step competitive research and analysis."""
import json
from typing import Any, Dict, List, Optional
from datetime import datetime
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, END
from langgraph.types import StreamWriter
from pydantic import BaseModel, Field
from app.agents.tools import (
    search_web,
    fetch_document,
    analyze_competitive_landscape,
    code_analysis,
    summarize_content
)


class ResearchState(BaseModel):
    """State for the research agent workflow."""
    topic: str
    research_type: str = "competitive"  # competitive, market, technology
    findings: List[Dict[str, Any]] = Field(default_factory=list)
    messages: List[Dict[str, str]] = Field(default_factory=list)
    current_step: str = "initialized"
    tool_calls: List[Dict[str, Any]] = Field(default_factory=list)
    token_count: int = 0
    latency_ms: float = 0.0
    started_at: Optional[str] = None
    

class ResearchAgent:
    """Research agent for competitive intelligence and market analysis."""
    
    def __init__(self, openai_api_key: str, model: str = "gpt-4"):
        """Initialize the research agent with LLM."""
        self.llm = ChatOpenAI(
            api_key=openai_api_key,
            model=model,
            temperature=0.7,
            max_tokens=4096
        )
        self.tools = {
            "search_web": search_web,
            "fetch_document": fetch_document,
            "analyze_competitive_landscape": analyze_competitive_landscape,
            "code_analysis": code_analysis,
            "summarize_content": summarize_content
        }
        self.workflow = self._build_workflow()
    
    def _build_workflow(self):
        """Build the research workflow graph."""
        workflow = StateGraph(ResearchState)
        
        # Define nodes
        workflow.add_node("plan", self._plan_research)
        workflow.add_node("execute", self._execute_research)
        workflow.add_node("analyze", self._analyze_findings)
        workflow.add_node("summarize", self._summarize_results)
        
        # Define edges
        workflow.add_edge("plan", "execute")
        workflow.add_edge("execute", "analyze")
        workflow.add_edge("analyze", "summarize")
        workflow.add_edge("summarize", END)
        
        # Set entry point
        workflow.set_entry_point("plan")
        
        return workflow.compile()
    
    async def _plan_research(self, state: ResearchState) -> ResearchState:
        """Plan the research approach."""
        state.started_at = datetime.now().isoformat()
        state.current_step = "research_planning"
        
        system_prompt = """You are a strategic research analyst. 
        Given a research topic, create a detailed research plan with specific steps.
        Return a JSON object with 'plan' array containing research steps."""
        
        message = HumanMessage(content=f"Create a research plan for: {state.topic}")
        
        response = self.llm.invoke([SystemMessage(content=system_prompt), message])
        
        state.messages.append({
            "role": "assistant",
            "content": response.content,
            "step": "planning"
        })
        
        state.tool_calls.append({
            "tool": "llm_planning",
            "timestamp": datetime.now().isoformat(),
            "input": state.topic,
            "step": "plan"
        })
        
        return state
    
    async def _execute_research(self, state: ResearchState) -> ResearchState:
        """Execute research using tools."""
        state.current_step = "research_execution"
        
        # Example: perform web search for the topic
        search_results = await search_web(state.topic, num_results=3)
        
        state.findings.append({
            "type": "web_search",
            "data": search_results,
            "timestamp": datetime.now().isoformat()
        })
        
        state.tool_calls.append({
            "tool": "search_web",
            "timestamp": datetime.now().isoformat(),
            "input": state.topic,
            "output_size": len(json.dumps(search_results)),
            "step": "execute"
        })
        
        # Example: competitive analysis
        if state.research_type == "competitive":
            competitive_analysis = analyze_competitive_landscape(
                company_name=state.topic,
                industry="Technology"
            )
            state.findings.append({
                "type": "competitive_analysis",
                "data": competitive_analysis,
                "timestamp": datetime.now().isoformat()
            })
            
            state.tool_calls.append({
                "tool": "analyze_competitive_landscape",
                "timestamp": datetime.now().isoformat(),
                "input": state.topic,
                "output_size": len(json.dumps(competitive_analysis)),
                "step": "execute"
            })
        
        return state
    
    async def _analyze_findings(self, state: ResearchState) -> ResearchState:
        """Analyze gathered findings."""
        state.current_step = "analysis"
        
        findings_summary = json.dumps(state.findings, indent=2)
        
        system_prompt = """You are a data analyst. 
        Analyze the research findings and provide insights, patterns, and conclusions.
        Return a JSON object with 'insights' array."""
        
        message = HumanMessage(content=f"Analyze these findings:\n{findings_summary}")
        
        response = self.llm.invoke([SystemMessage(content=system_prompt), message])
        
        state.messages.append({
            "role": "assistant",
            "content": response.content,
            "step": "analysis"
        })
        
        state.tool_calls.append({
            "tool": "llm_analysis",
            "timestamp": datetime.now().isoformat(),
            "findings_count": len(state.findings),
            "step": "analyze"
        })
        
        return state
    
    async def _summarize_results(self, state: ResearchState) -> ResearchState:
        """Summarize all findings into a report."""
        state.current_step = "summary"
        
        findings_summary = json.dumps(state.findings, indent=2)
        summary_result = summarize_content(findings_summary, max_length=500)
        
        state.findings.append({
            "type": "final_summary",
            "data": summary_result,
            "timestamp": datetime.now().isoformat()
        })
        
        state.tool_calls.append({
            "tool": "summarize_content",
            "timestamp": datetime.now().isoformat(),
            "step": "summarize"
        })
        
        # Calculate latency
        started = datetime.fromisoformat(state.started_at)
        state.latency_ms = (datetime.now() - started).total_seconds() * 1000
        
        return state
    
    async def research(self, topic: str, research_type: str = "competitive") -> Dict[str, Any]:
        """
        Execute full research workflow.
        
        Args:
            topic: Research topic
            research_type: Type of research (competitive, market, technology)
            
        Returns:
            Research results with findings and metrics
        """
        initial_state = ResearchState(
            topic=topic,
            research_type=research_type
        )
        
        result = await self.workflow.ainvoke(initial_state)
        
        return {
            "topic": result.topic,
            "research_type": result.research_type,
            "findings": result.findings,
            "messages": result.messages,
            "tool_calls": result.tool_calls,
            "latency_ms": result.latency_ms,
            "total_steps": len(result.tool_calls),
            "started_at": result.started_at,
            "completed_at": datetime.now().isoformat()
        }
