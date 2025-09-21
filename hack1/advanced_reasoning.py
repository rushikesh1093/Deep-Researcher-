"""
Advanced Reasoning Engine
Enhanced multi-step reasoning capabilities for the Deep Researcher Agent
"""

import re
import json
from typing import List, Dict, Any, Tuple, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class AdvancedReasoningEngine:
    """Enhanced reasoning engine with sophisticated query decomposition"""
    
    def __init__(self):
        self.reasoning_steps = []
        self.current_context = {}
        self.query_history = []
        
    def decompose_query(self, query: str) -> List[Dict[str, Any]]:
        """
        Decompose complex queries into smaller, manageable sub-queries
        with reasoning steps and dependencies
        """
        self.reasoning_steps = []
        self.current_context = {"original_query": query}
        
        # Step 1: Analyze query type and complexity
        query_analysis = self._analyze_query_complexity(query)
        self.reasoning_steps.append({
            "step": 1,
            "type": "query_analysis",
            "description": "Analyzing query complexity and type",
            "result": query_analysis,
            "timestamp": datetime.now().isoformat()
        })
        
        # Step 2: Extract key concepts and entities
        concepts = self._extract_concepts(query)
        self.reasoning_steps.append({
            "step": 2,
            "type": "concept_extraction",
            "description": "Extracting key concepts and entities",
            "result": concepts,
            "timestamp": datetime.now().isoformat()
        })
        
        # Step 3: Generate sub-queries based on query type
        sub_queries = self._generate_sub_queries(query, query_analysis, concepts)
        self.reasoning_steps.append({
            "step": 3,
            "type": "sub_query_generation",
            "description": "Generating sub-queries for comprehensive research",
            "result": sub_queries,
            "timestamp": datetime.now().isoformat()
        })
        
        # Step 4: Determine search strategy
        search_strategy = self._determine_search_strategy(query_analysis, concepts)
        self.reasoning_steps.append({
            "step": 4,
            "type": "strategy_determination",
            "description": "Determining optimal search strategy",
            "result": search_strategy,
            "timestamp": datetime.now().isoformat()
        })
        
        # Step 5: Plan synthesis approach
        synthesis_plan = self._plan_synthesis(query_analysis, sub_queries)
        self.reasoning_steps.append({
            "step": 5,
            "type": "synthesis_planning",
            "description": "Planning how to synthesize results",
            "result": synthesis_plan,
            "timestamp": datetime.now().isoformat()
        })
        
        return self.reasoning_steps
    
    def _analyze_query_complexity(self, query: str) -> Dict[str, Any]:
        """Analyze the complexity and type of the query"""
        complexity_indicators = {
            "has_multiple_questions": len(re.findall(r'\?', query)) > 1,
            "has_conjunctions": any(word in query.lower() for word in ['and', 'or', 'but', 'however', 'although']),
            "has_comparisons": any(word in query.lower() for word in ['compare', 'versus', 'vs', 'difference', 'similarity']),
            "has_temporal_elements": any(word in query.lower() for word in ['when', 'time', 'history', 'evolution', 'development']),
            "has_causal_elements": any(word in query.lower() for word in ['why', 'how', 'cause', 'effect', 'because', 'due to']),
            "has_quantitative_elements": any(word in query.lower() for word in ['how many', 'how much', 'number', 'amount', 'percentage']),
            "query_length": len(query.split()),
            "has_technical_terms": len(re.findall(r'\b[A-Z][a-z]+\b', query)) > 2
        }
        
        # Determine query type
        query_type = "simple"
        if complexity_indicators["has_multiple_questions"]:
            query_type = "multi_question"
        elif complexity_indicators["has_comparisons"]:
            query_type = "comparative"
        elif complexity_indicators["has_temporal_elements"]:
            query_type = "temporal"
        elif complexity_indicators["has_causal_elements"]:
            query_type = "causal"
        elif complexity_indicators["has_quantitative_elements"]:
            query_type = "quantitative"
        elif complexity_indicators["query_length"] > 10:
            query_type = "complex"
        
        complexity_score = sum(complexity_indicators.values()) / len(complexity_indicators)
        
        return {
            "query_type": query_type,
            "complexity_score": complexity_score,
            "indicators": complexity_indicators,
            "requires_multi_step": complexity_score > 0.5
        }
    
    def _extract_concepts(self, query: str) -> Dict[str, List[str]]:
        """Extract key concepts, entities, and relationships from the query"""
        # Simple concept extraction (can be enhanced with NER)
        concepts = {
            "main_topic": [],
            "related_terms": [],
            "entities": [],
            "action_words": [],
            "modifiers": []
        }
        
        # Extract main topic (usually the subject)
        words = query.lower().split()
        
        # Common action words
        action_words = ['what', 'how', 'why', 'when', 'where', 'who', 'explain', 'describe', 'analyze', 'compare']
        concepts["action_words"] = [word for word in words if word in action_words]
        
        # Extract entities (capitalized words)
        entities = re.findall(r'\b[A-Z][a-z]+\b', query)
        concepts["entities"] = entities
        
        # Extract technical terms (words with specific patterns)
        technical_terms = re.findall(r'\b[a-z]+(?:tion|sion|ment|ing|ity|ism)\b', query.lower())
        concepts["related_terms"] = technical_terms
        
        # Extract modifiers
        modifiers = ['best', 'worst', 'most', 'least', 'important', 'significant', 'major', 'minor']
        concepts["modifiers"] = [word for word in words if word in modifiers]
        
        return concepts
    
    def _generate_sub_queries(self, query: str, analysis: Dict, concepts: Dict) -> List[Dict[str, Any]]:
        """Generate sub-queries based on query analysis"""
        sub_queries = []
        
        if analysis["query_type"] == "comparative":
            # For comparative queries, create separate queries for each entity
            entities = concepts["entities"]
            if len(entities) >= 2:
                for i, entity in enumerate(entities):
                    sub_query = f"What is {entity} and its key characteristics?"
                    sub_queries.append({
                        "query": sub_query,
                        "priority": 1,
                        "type": "entity_analysis",
                        "entity": entity
                    })
                
                # Add comparison query
                sub_queries.append({
                    "query": f"How do {entities[0]} and {entities[1]} compare?",
                    "priority": 2,
                    "type": "comparison",
                    "entities": entities
                })
        
        elif analysis["query_type"] == "temporal":
            # For temporal queries, break down by time periods
            sub_queries.append({
                "query": f"What is the historical background of {concepts['entities'][0] if concepts['entities'] else 'this topic'}?",
                "priority": 1,
                "type": "historical_context"
            })
            sub_queries.append({
                "query": f"What is the current state of {concepts['entities'][0] if concepts['entities'] else 'this topic'}?",
                "priority": 2,
                "type": "current_state"
            })
            sub_queries.append({
                "query": f"What are the future prospects of {concepts['entities'][0] if concepts['entities'] else 'this topic'}?",
                "priority": 3,
                "type": "future_outlook"
            })
        
        elif analysis["query_type"] == "causal":
            # For causal queries, break down cause and effect
            sub_queries.append({
                "query": f"What are the causes of {concepts['entities'][0] if concepts['entities'] else 'this phenomenon'}?",
                "priority": 1,
                "type": "causes"
            })
            sub_queries.append({
                "query": f"What are the effects of {concepts['entities'][0] if concepts['entities'] else 'this phenomenon'}?",
                "priority": 2,
                "type": "effects"
            })
            sub_queries.append({
                "query": f"How do the causes and effects relate to each other?",
                "priority": 3,
                "type": "relationship"
            })
        
        else:
            # For other query types, create general sub-queries
            if concepts["entities"]:
                for entity in concepts["entities"]:
                    sub_queries.append({
                        "query": f"What is {entity}?",
                        "priority": 1,
                        "type": "definition"
                    })
                    sub_queries.append({
                        "query": f"How does {entity} work?",
                        "priority": 2,
                        "type": "mechanism"
                    })
            
            # Add context queries
            sub_queries.append({
                "query": f"What is the context and background of {query}?",
                "priority": 3,
                "type": "context"
            })
        
        return sub_queries
    
    def _determine_search_strategy(self, analysis: Dict, concepts: Dict) -> Dict[str, Any]:
        """Determine the optimal search strategy based on query analysis"""
        strategy = {
            "search_depth": "shallow",
            "max_results": 5,
            "similarity_threshold": 0.3,
            "focus_areas": [],
            "exclude_terms": [],
            "time_range": "all"
        }
        
        if analysis["complexity_score"] > 0.7:
            strategy["search_depth"] = "deep"
            strategy["max_results"] = 10
            strategy["similarity_threshold"] = 0.2
        
        if analysis["query_type"] == "quantitative":
            strategy["focus_areas"] = ["statistics", "data", "numbers", "metrics"]
        
        if analysis["query_type"] == "temporal":
            strategy["focus_areas"] = ["history", "timeline", "evolution", "development"]
        
        if concepts["modifiers"]:
            if "best" in concepts["modifiers"] or "most" in concepts["modifiers"]:
                strategy["focus_areas"].append("advantages", "benefits", "strengths")
            elif "worst" in concepts["modifiers"] or "least" in concepts["modifiers"]:
                strategy["focus_areas"].append("disadvantages", "problems", "weaknesses")
        
        return strategy
    
    def _plan_synthesis(self, analysis: Dict, sub_queries: List[Dict]) -> Dict[str, Any]:
        """Plan how to synthesize the results from sub-queries"""
        synthesis_plan = {
            "approach": "sequential",
            "synthesis_steps": [],
            "output_format": "comprehensive_report",
            "confidence_weighting": True
        }
        
        if analysis["query_type"] == "comparative":
            synthesis_plan["approach"] = "comparative"
            synthesis_plan["synthesis_steps"] = [
                "extract_key_features",
                "identify_differences",
                "identify_similarities",
                "create_comparison_matrix",
                "generate_summary"
            ]
        
        elif analysis["query_type"] == "temporal":
            synthesis_plan["approach"] = "chronological"
            synthesis_plan["synthesis_steps"] = [
                "organize_by_timeline",
                "identify_key_events",
                "analyze_trends",
                "project_future",
                "create_timeline_summary"
            ]
        
        elif analysis["query_type"] == "causal":
            synthesis_plan["approach"] = "causal_chain"
            synthesis_plan["synthesis_steps"] = [
                "map_causes",
                "map_effects",
                "identify_relationships",
                "create_causal_diagram",
                "generate_explanation"
            ]
        
        else:
            synthesis_plan["synthesis_steps"] = [
                "gather_information",
                "identify_key_points",
                "organize_by_importance",
                "create_coherent_narrative",
                "add_insights"
            ]
        
        return synthesis_plan
    
    def synthesize_results(self, sub_results: List[Dict[str, Any]], 
                          synthesis_plan: Dict[str, Any]) -> Dict[str, Any]:
        """Synthesize results from sub-queries into a coherent response"""
        synthesis_steps = synthesis_plan.get("synthesis_steps", [])
        approach = synthesis_plan.get("approach", "sequential")
        
        synthesized_result = {
            "original_query": self.current_context.get("original_query", ""),
            "synthesis_approach": approach,
            "synthesis_steps": synthesis_steps,
            "sub_results": sub_results,
            "synthesized_content": "",
            "confidence": 0.0,
            "key_insights": [],
            "reasoning_trace": self.reasoning_steps
        }
        
        if approach == "comparative":
            synthesized_result = self._synthesize_comparative(sub_results, synthesis_steps)
        elif approach == "chronological":
            synthesized_result = self._synthesize_chronological(sub_results, synthesis_steps)
        elif approach == "causal_chain":
            synthesized_result = self._synthesize_causal(sub_results, synthesis_steps)
        else:
            synthesized_result = self._synthesize_sequential(sub_results, synthesis_steps)
        
        # Calculate overall confidence
        if sub_results:
            confidences = [result.get('analysis', {}).get('confidence', 0) for result in sub_results]
            synthesized_result["confidence"] = sum(confidences) / len(confidences)
        
        return synthesized_result
    
    def _synthesize_comparative(self, sub_results: List[Dict], steps: List[str]) -> Dict[str, Any]:
        """Synthesize comparative results"""
        # Implementation for comparative synthesis
        return {
            "synthesized_content": "Comparative analysis synthesized",
            "key_insights": ["Comparison completed"],
            "comparison_matrix": {}
        }
    
    def _synthesize_chronological(self, sub_results: List[Dict], steps: List[str]) -> Dict[str, Any]:
        """Synthesize chronological results"""
        # Implementation for chronological synthesis
        return {
            "synthesized_content": "Chronological analysis synthesized",
            "key_insights": ["Timeline completed"],
            "timeline": []
        }
    
    def _synthesize_causal(self, sub_results: List[Dict], steps: List[str]) -> Dict[str, Any]:
        """Synthesize causal results"""
        # Implementation for causal synthesis
        return {
            "synthesized_content": "Causal analysis synthesized",
            "key_insights": ["Causal relationships identified"],
            "causal_chain": []
        }
    
    def _synthesize_sequential(self, sub_results: List[Dict], steps: List[str]) -> Dict[str, Any]:
        """Synthesize sequential results"""
        # Implementation for sequential synthesis
        return {
            "synthesized_content": "Sequential analysis synthesized",
            "key_insights": ["Analysis completed"],
            "structured_content": []
        }
    
    def get_reasoning_explanation(self) -> str:
        """Get a human-readable explanation of the reasoning process"""
        explanation = "## Reasoning Process\n\n"
        
        for step in self.reasoning_steps:
            explanation += f"### Step {step['step']}: {step['description']}\n"
            explanation += f"**Type**: {step['type']}\n"
            explanation += f"**Result**: {json.dumps(step['result'], indent=2)}\n\n"
        
        return explanation
    
    def update_context(self, new_context: Dict[str, Any]):
        """Update the current reasoning context"""
        self.current_context.update(new_context)
    
    def get_context(self) -> Dict[str, Any]:
        """Get the current reasoning context"""
        return self.current_context.copy()
