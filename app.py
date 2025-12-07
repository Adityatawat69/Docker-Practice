from flask import Flask
import redis

app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379)

@app.route('/')
def home():
    cache.incr('hits')
    hits = cache.get('hits').decode()
    return f"Hello from Docker Compose! You visited this page {hits} times."

if __name__ == "__main__":
    # IMPORTANT: host=0.0.0.0 so it's accessible from outside the container
    app.run(host="0.0.0.0", port=5000)
