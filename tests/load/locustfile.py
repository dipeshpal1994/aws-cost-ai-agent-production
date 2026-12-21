
from locust import HttpUser, task
class User(HttpUser):
    @task
    def health(self):
        self.client.get("/")
