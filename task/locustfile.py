from locust import HttpUser, task, between

class TicketUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def process_ticket(self):
        self.client.post("/process-ticket", json={
            "text": "My application is crashing when I try to save. This is urgent!"
        })

    @task(3)
    def health_check(self):
        self.client.get("/health")
