"""
Research Analytics Module
Advanced analytics and insights for the Deep Researcher Agent
"""

import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from pathlib import Path
import numpy as np

class ResearchAnalytics:
    """Advanced analytics for research patterns and insights"""
    
    def __init__(self, research_history_path: str = "./research_history.json"):
        self.research_history_path = research_history_path
        self.history_data = self._load_history()
    
    def _load_history(self) -> List[Dict]:
        """Load research history from file"""
        try:
            if Path(self.research_history_path).exists():
                with open(self.research_history_path, 'r') as f:
                    return json.load(f)
            return []
        except Exception:
            return []
    
    def _save_history(self):
        """Save research history to file"""
        try:
            with open(self.research_history_path, 'w') as f:
                json.dump(self.history_data, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save research history: {e}")
    
    def add_research_session(self, query: str, result: Dict[str, Any], 
                           timestamp: Optional[datetime] = None):
        """Add a research session to analytics"""
        if timestamp is None:
            timestamp = datetime.now()
        
        session_data = {
            "timestamp": timestamp.isoformat(),
            "query": query,
            "confidence": result.get('analysis', {}).get('confidence', 0),
            "sources_found": result.get('analysis', {}).get('num_sources', 0),
            "query_length": len(query),
            "response_time": result.get('response_time', 0),
            "follow_up_questions": len(result.get('follow_up_questions', [])),
            "exported": result.get('exported', False)
        }
        
        self.history_data.append(session_data)
        self._save_history()
    
    def get_research_insights(self) -> Dict[str, Any]:
        """Get comprehensive research insights"""
        if not self.history_data:
            return {"message": "No research data available"}
        
        df = pd.DataFrame(self.history_data)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        insights = {
            "total_queries": len(df),
            "average_confidence": df['confidence'].mean(),
            "average_sources": df['sources_found'].mean(),
            "average_query_length": df['query_length'].mean(),
            "total_sources_used": df['sources_found'].sum(),
            "high_confidence_queries": len(df[df['confidence'] > 0.8]),
            "low_confidence_queries": len(df[df['confidence'] < 0.5]),
            "most_productive_hour": self._get_most_productive_hour(df),
            "query_trends": self._analyze_query_trends(df),
            "confidence_distribution": self._get_confidence_distribution(df),
            "source_utilization": self._analyze_source_utilization(df)
        }
        
        return insights
    
    def _get_most_productive_hour(self, df: pd.DataFrame) -> int:
        """Find the hour with most research activity"""
        df['hour'] = df['timestamp'].dt.hour
        return df['hour'].mode().iloc[0] if not df['hour'].mode().empty else 0
    
    def _analyze_query_trends(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze query patterns and trends"""
        # Daily activity
        df['date'] = df['timestamp'].dt.date
        daily_activity = df.groupby('date').size().to_dict()
        
        # Query length trends
        df['query_length_category'] = pd.cut(
            df['query_length'], 
            bins=[0, 20, 50, 100, float('inf')], 
            labels=['Short', 'Medium', 'Long', 'Very Long']
        )
        length_distribution = df['query_length_category'].value_counts().to_dict()
        
        return {
            "daily_activity": daily_activity,
            "length_distribution": length_distribution,
            "recent_queries": df['query'].tail(5).tolist()
        }
    
    def _get_confidence_distribution(self, df: pd.DataFrame) -> Dict[str, int]:
        """Get confidence score distribution"""
        confidence_ranges = {
            "Very Low (0-0.2)": len(df[(df['confidence'] >= 0) & (df['confidence'] < 0.2)]),
            "Low (0.2-0.4)": len(df[(df['confidence'] >= 0.2) & (df['confidence'] < 0.4)]),
            "Medium (0.4-0.6)": len(df[(df['confidence'] >= 0.4) & (df['confidence'] < 0.6)]),
            "High (0.6-0.8)": len(df[(df['confidence'] >= 0.6) & (df['confidence'] < 0.8)]),
            "Very High (0.8-1.0)": len(df[(df['confidence'] >= 0.8) & (df['confidence'] <= 1.0)])
        }
        return confidence_ranges
    
    def _analyze_source_utilization(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze how sources are being utilized"""
        return {
            "average_sources_per_query": df['sources_found'].mean(),
            "max_sources_used": df['sources_found'].max(),
            "queries_with_no_sources": len(df[df['sources_found'] == 0]),
            "high_source_queries": len(df[df['sources_found'] > 5])
        }
    
    def generate_analytics_report(self) -> str:
        """Generate a comprehensive analytics report"""
        insights = self.get_research_insights()
        
        report = f"""
# Research Analytics Report
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Overview
- **Total Queries**: {insights['total_queries']}
- **Average Confidence**: {insights['average_confidence']:.2f}
- **Average Sources per Query**: {insights['average_sources']:.1f}
- **Total Sources Used**: {insights['total_sources_used']}

## Performance Metrics
- **High Confidence Queries**: {insights['high_confidence_queries']} ({insights['high_confidence_queries']/insights['total_queries']*100:.1f}%)
- **Low Confidence Queries**: {insights['low_confidence_queries']} ({insights['low_confidence_queries']/insights['total_queries']*100:.1f}%)
- **Most Productive Hour**: {insights['most_productive_hour']}:00

## Query Analysis
- **Average Query Length**: {insights['average_query_length']:.1f} characters
- **Query Length Distribution**:
"""
        
        for category, count in insights['query_trends']['length_distribution'].items():
            report += f"  - {category}: {count} queries\n"
        
        report += f"""
## Confidence Distribution
"""
        for range_name, count in insights['confidence_distribution'].items():
            report += f"  - {range_name}: {count} queries\n"
        
        report += f"""
## Source Utilization
- **Average Sources per Query**: {insights['source_utilization']['average_sources_per_query']:.1f}
- **Maximum Sources Used**: {insights['source_utilization']['max_sources_used']}
- **Queries with No Sources**: {insights['source_utilization']['queries_with_no_sources']}
- **High Source Queries (>5 sources)**: {insights['source_utilization']['high_source_queries']}

## Recent Queries
"""
        for i, query in enumerate(insights['query_trends']['recent_queries'], 1):
            report += f"{i}. {query}\n"
        
        return report
    
    def create_visualizations(self) -> Dict[str, Any]:
        """Create visualization data for charts"""
        if not self.history_data:
            return {}
        
        df = pd.DataFrame(self.history_data)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        visualizations = {}
        
        # Confidence over time
        fig_confidence = px.line(
            df, x='timestamp', y='confidence',
            title='Confidence Scores Over Time',
            labels={'confidence': 'Confidence Score', 'timestamp': 'Time'}
        )
        visualizations['confidence_timeline'] = fig_confidence.to_json()
        
        # Sources used over time
        fig_sources = px.bar(
            df, x='timestamp', y='sources_found',
            title='Sources Used Over Time',
            labels={'sources_found': 'Number of Sources', 'timestamp': 'Time'}
        )
        visualizations['sources_timeline'] = fig_sources.to_json()
        
        # Confidence distribution
        fig_dist = px.histogram(
            df, x='confidence', nbins=20,
            title='Confidence Score Distribution',
            labels={'confidence': 'Confidence Score', 'count': 'Number of Queries'}
        )
        visualizations['confidence_distribution'] = fig_dist.to_json()
        
        # Query length vs confidence
        fig_scatter = px.scatter(
            df, x='query_length', y='confidence',
            title='Query Length vs Confidence',
            labels={'query_length': 'Query Length (characters)', 'confidence': 'Confidence Score'}
        )
        visualizations['query_confidence_scatter'] = fig_scatter.to_json()
        
        return visualizations
