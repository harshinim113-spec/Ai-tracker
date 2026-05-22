import json
import random

class AIEngine:
    def __init__(self):
        self.strategies = {
            "focus": [
                "• **Deep Work Protocol**: Shut down all notifications for 90 minutes.",
                "• **Cognitive Load Management**: Break the task into 3 non-overlapping sub-phases.",
                "• **Environmental Priming**: Clear your physical workspace of any non-related items.",
                "• **Pomodoro Elite**: 50 mins work / 10 mins recovery for maximum neural efficiency."
            ],
            "planning": [
                "• **Eisenhower Matrix**: Categorize your sub-tasks by Urgency vs Importance.",
                "• **Eat the Frog**: Execute the most psychologically taxing sub-task first.",
                "• **Time Blocking**: Allocate specific hourly slots in your calendar for these items.",
                "• **Objective Alignment**: Ensure this task directly contributes to your weekly OKR."
            ],
            "procrastination": [
                "• **The 2-Minute Rule**: If it takes less than 2 mins, deploy immediately.",
                "• **Momentum Building**: Start with the easiest sub-task to trigger dopamine release.",
                "• **Implementation Intentions**: Say 'I will do [X] at [Time] in [Location]'.",
                "• **Temptation Bundling**: Only allow yourself a specific reward while finishing this."
            ],
            "analytics_strategy": [
                "• **Pareto Optimization**: Identify the 20% of effort that will yield 80% of the result.",
                "• **Velocity Tracking**: Measure your completion rate per hour to forecast deadlines.",
                "• **Bottleneck Analysis**: Locate the stage where tasks 'sit' the longest.",
                "• **Retrospective Protocol**: Analyze completed tasks to identify repeatable success patterns."
            ]
        }
        
    def detect_priority(self, task_text):
        high_indicators = ["urgent", "deadline", "client", "important", "boss", "ASAP"]
        low_indicators = ["maybe", "later", "someday", "misc"]
        if any(word in task_text.lower() for word in high_indicators): return "High"
        if any(word in task_text.lower() for word in low_indicators): return "Low"
        return "Medium"

    def detect_category(self, task_text):
        text = task_text.lower()
        if any(word in text for word in ["code", "dev", "bug", "software", "app", "build"]): return "Work"
        if any(word in text for word in ["study", "learn", "read", "exam"]): return "Study"
        if any(word in text for word in ["pay", "money", "check", "buy"]): return "Finance"
        if any(word in text for word in ["gym", "run", "health", "workout"]): return "Health"
        return "General"

    def get_suggestions(self, task_text):
        p = self.detect_priority(task_text)
        if p == "High": return self.strategies["focus"]
        if p == "Low": return self.strategies["procrastination"]
        return self.strategies["planning"]

    def get_chat_response(self, query):
        q = query.strip().lower()
        words = q.split()
        report_start = "<div style='font-family: Calibri, sans-serif; line-height: 1.6; color: #1e293b;'>"
        report_end = "</div>"
        
        # Scenario 1: Strategic Keywords
        if "focus" in q or "concentrate" in q:
            header = "<h3 style='color: #2563eb;'>STRATEGIC FOCUS REPORT</h3>"
            body = "<p>To maximize neural throughput, I recommend the following sequence:</p>"
            items = "".join([f"<li>{s}</li>" for s in self.strategies["focus"]])
            return f"{report_start}{header}{body}<ul>{items}</ul>{report_end}"
            
        if "plan" in q or "roadmap" in q:
            header = "<h3 style='color: #2563eb;'>EXECUTION ROADMAP</h3>"
            body = "<p>Your objective requires a structured tactical approach:</p>"
            items = "".join([f"<li>{s}</li>" for s in self.strategies["planning"]])
            return f"{report_start}{header}{body}<ul>{items}</ul>{report_end}"
            
        if "analytic" in q or "performance" in q:
            header = "<h3 style='color: #059669;'>PERFORMANCE ANALYTICS REPORT</h3>"
            body = "<p>Based on efficiency patterns, consider these optimizations:</p>"
            items = "".join([f"<li>{s}</li>" for s in self.strategies["analytics_strategy"]])
            return f"{report_start}{header}{body}<ul>{items}</ul>{report_end}"

        # Scenario 2: Project/Complex Detailed Breakdown
        if len(words) > 2:
            target = query.upper()
            header = f"<h3 style='color: #4f46e5;'>TECHNICAL ARCHITECTURE: {target}</h3>"
            body = f"<p>I have analyzed your request for <b>{query}</b>. Here is the professional tactical breakdown:</p>"
            
            steps = [
                f"<b>Phase 1: Initial Discovery</b> - Analyze the core constraints of {query}.",
                f"<b>Phase 2: Architectural Design</b> - Define the underlying structural model for {words[0] if words else ''} systems.",
                f"<b>Phase 3: Component Development</b> - Focus on high-impact modules to ensure early viability.",
                f"<b>Phase 4: Optimization & Scaling</b> - Refine performance and prepare for deployment.",
                "<b>Phase 5: Final Review</b> - Conduct a 360-degree audit against original KPIs."
            ]
            
            roadmap = "".join([f"<li style='margin-bottom: 8px;'>{s}</li>" for s in steps])
            
            recommendation = f"<div style='background: #f1f5f9; padding: 10px; border-radius: 8px; border-left: 4px solid #4f46e5; margin-top: 15px;'>"
            recommendation += "<b>ELITE RECOMMENDATION:</b> Focus on the <i>'Critical Path'</i> methodology. Identify the one step that, if completed, makes all other steps unnecessary or easier."
            recommendation += "</div>"
            
            return f"{report_start}{header}{body}<ul>{roadmap}</ul>{recommendation}{report_end}"

        # Scenario 3: Short queries
        header = "<h3 style='color: #1e293b;'>STRATEGIC BRIEFING</h3>"
        body = f"<p>I am ready to analyze <b>'{query}'</b>. Please provide more context or specific constraints for a full Technical Architecture report.</p>"
        body += "<p><b>Common Entry Points:</b><br>• 'Build a new web app'<br>• 'Plan my marketing strategy'<br>• 'Optimize student management system'</p>"
        return f"{report_start}{header}{body}{report_end}"
