from locust import HttpUser, task, between
from random import randint

class WebsiteUser(HttpUser):
    wait_time = between(1, 5)
    @task(2)
    def view_posts(self):
        category_id = randint(1, 10)
        self.client.get(f'/blog/posts/?category_id={category_id}', name='/blog/posts/')

    @task(4)
    def view_post(self):
        post_id = randint(1, 49)

        self.client.get(f'/blog/posts/{post_id}/', name='/blog/posts/:id/')

