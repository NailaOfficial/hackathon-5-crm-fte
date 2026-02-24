import random
from locust import HttpUser, task, between

CATEGORIES = ["general", "technical", "billing", "feedback", "bug_report"]
PRIORITIES = ["low", "medium", "high"]


class WebFormUser(HttpUser):
    wait_time = between(2, 8)
    weight = 4

    @task(5)
    def submit_form(self):
        uid = random.randint(1, 100000)
        self.client.post("/support/submit", json={
            "name": f"Load Test User {uid}",
            "email": f"loadtest.{uid}@testdomain.com",
            "subject": "Load test support request",
            "category": random.choice(CATEGORIES),
            "priority": random.choice(PRIORITIES),
            "message": f"This is a load test message verifying system performance. User ID: {uid}",
        }, name="/support/submit")

    @task(1)
    def check_categories(self):
        self.client.get("/support/categories", name="/support/categories")


class HealthMonitor(HttpUser):
    wait_time = between(10, 30)
    weight = 1

    @task
    def check_health(self):
        self.client.get("/health", name="/health")

    @task
    def check_metrics(self):
        self.client.get("/metrics/summary", name="/metrics/summary")
