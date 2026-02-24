"""
TechCorp Customer Success - Metrics Collector
Collects and reports system performance metrics
"""
import asyncio
import logging
import os
import json
from datetime import datetime, timedelta
from typing import Dict, List
from collections import defaultdict

logger = logging.getLogger(__name__)


class MetricsCollector:
    """Collects real-time metrics from the customer success system"""

    def __init__(self):
        self.metrics: Dict = {
            "tickets": defaultdict(int),
            "response_times": [],
            "ai_accuracy": [],
            "channel_stats": defaultdict(int),
            "hourly_volume": defaultdict(int),
            "satisfaction_scores": [],
            "escalations": 0,
            "start_time": datetime.utcnow().isoformat(),
        }
        self.running = False

    def record_ticket(self, ticket_id: str, category: str, priority: str,
                     channel: str, response_time_ms: float = None):
        """Record a new ticket metric"""
        self.metrics["tickets"]["total"] += 1
        self.metrics["tickets"][f"category_{category}"] += 1
        self.metrics["tickets"][f"priority_{priority}"] += 1
        self.metrics["channel_stats"][channel] += 1

        hour_key = datetime.utcnow().strftime("%Y-%m-%d-%H")
        self.metrics["hourly_volume"][hour_key] += 1

        if response_time_ms:
            self.metrics["response_times"].append(response_time_ms)
            # Keep only last 1000 response times
            if len(self.metrics["response_times"]) > 1000:
                self.metrics["response_times"] = self.metrics["response_times"][-1000:]

        logger.info(f"Ticket recorded: {ticket_id} | {category} | {channel}")

    def record_ai_response(self, ticket_id: str, success: bool,
                          confidence: float = None, escalated: bool = False):
        """Record AI response quality metrics"""
        self.metrics["ai_accuracy"].append(1 if success else 0)
        if escalated:
            self.metrics["escalations"] += 1
        if confidence:
            logger.debug(f"AI confidence for {ticket_id}: {confidence:.2f}")

    def record_satisfaction(self, ticket_id: str, score: int):
        """Record customer satisfaction score (1-5)"""
        self.metrics["satisfaction_scores"].append(score)
        logger.info(f"Satisfaction recorded: {ticket_id} → {score}/5")

    def get_summary(self) -> dict:
        """Get current metrics summary"""
        total = self.metrics["tickets"]["total"]
        response_times = self.metrics["response_times"]
        ai_scores = self.metrics["ai_accuracy"]
        satisfaction = self.metrics["satisfaction_scores"]

        return {
            "timestamp": datetime.utcnow().isoformat(),
            "uptime_since": self.metrics["start_time"],
            "tickets": {
                "total": total,
                "by_channel": dict(self.metrics["channel_stats"]),
                "by_category": {
                    k.replace("category_", ""): v
                    for k, v in self.metrics["tickets"].items()
                    if k.startswith("category_")
                },
                "by_priority": {
                    k.replace("priority_", ""): v
                    for k, v in self.metrics["tickets"].items()
                    if k.startswith("priority_")
                },
            },
            "performance": {
                "avg_response_time_ms": (
                    sum(response_times) / len(response_times)
                    if response_times else 0
                ),
                "min_response_time_ms": min(response_times) if response_times else 0,
                "max_response_time_ms": max(response_times) if response_times else 0,
                "p95_response_time_ms": (
                    sorted(response_times)[int(len(response_times) * 0.95)]
                    if len(response_times) > 20 else 0
                ),
            },
            "ai": {
                "total_responses": len(ai_scores),
                "success_rate": (
                    f"{sum(ai_scores)/len(ai_scores)*100:.1f}%"
                    if ai_scores else "N/A"
                ),
                "escalation_rate": (
                    f"{self.metrics['escalations']/total*100:.1f}%"
                    if total > 0 else "0%"
                ),
            },
            "satisfaction": {
                "avg_score": (
                    f"{sum(satisfaction)/len(satisfaction):.2f}/5"
                    if satisfaction else "N/A"
                ),
                "total_ratings": len(satisfaction),
                "5_star_rate": (
                    f"{satisfaction.count(5)/len(satisfaction)*100:.1f}%"
                    if satisfaction else "0%"
                ),
            },
            "hourly_volume": dict(
                sorted(self.metrics["hourly_volume"].items())[-24:]
            ),
        }

    async def run_periodic_report(self, interval_seconds: int = 300):
        """Run periodic metrics reporting"""
        self.running = True
        logger.info(f"Metrics collector started — reporting every {interval_seconds}s")

        while self.running:
            await asyncio.sleep(interval_seconds)
            summary = self.get_summary()
            logger.info("=== METRICS REPORT ===")
            logger.info(json.dumps(summary, indent=2))

            # Save to file
            metrics_dir = os.path.join(os.path.dirname(__file__), "..", "metrics")
            os.makedirs(metrics_dir, exist_ok=True)
            metrics_file = os.path.join(
                metrics_dir,
                f"metrics_{datetime.utcnow().strftime('%Y%m%d_%H')}.json"
            )
            with open(metrics_file, "w") as f:
                json.dump(summary, f, indent=2)

    def stop(self):
        self.running = False
        logger.info("Metrics collector stopped")


# ─── SINGLETON ────────────────────────────────────────────────────────────────
_collector = None

def get_metrics_collector() -> MetricsCollector:
    global _collector
    if _collector is None:
        _collector = MetricsCollector()
    return _collector


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    collector = get_metrics_collector()

    # Demo
    collector.record_ticket("TC-001", "technical", "high", "web", 1250.5)
    collector.record_ticket("TC-002", "billing", "medium", "email", 980.2)
    collector.record_ticket("TC-003", "account", "critical", "whatsapp", 2100.0)
    collector.record_ai_response("TC-001", True, 0.94)
    collector.record_ai_response("TC-002", True, 0.87)
    collector.record_satisfaction("TC-001", 5)
    collector.record_satisfaction("TC-002", 4)

    import json
    print(json.dumps(collector.get_summary(), indent=2))
