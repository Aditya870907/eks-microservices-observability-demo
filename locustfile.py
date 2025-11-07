from locust import HttpUser, task, between

class MicroserviceUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def view_homepage(self):
        self.client.get("/")

    @task(2)
    def view_product(self):
        self.client.get("/product/OLJCESPC7Z")

    @task(1)
    def add_to_cart(self):
        self.client.post("/cart", json={"product_id": "OLJCESPC7Z", "quantity": 1})
