from playwright.sync_api import APIRequestContext

class APIClient:
    def __init__(self, request: APIRequestContext, base_url: str):
        self.request = request
        self.base_url = base_url.rstrip("/")

    def get_post(self, post_id: int):
        return self.request.get(f"{self.base_url}/posts/{post_id}")

    def create_post(self, payload: dict):
        return self.request.post(f"{self.base_url}/posts", data=payload)

    def get_posts(self):
        return self.request.get(f"{self.base_url}/posts")
