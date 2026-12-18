from fastapi import FastAPI
from app.api.v1.routes import health, posts, profile


app = FastAPI(
    title="SocialHub", description="Social Media Platform Backend",
               version="1.0.0"
               )

app.get("/")
def root():
    return {"message": "Welcome to SocialHub API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

app.include_router(health.router, prefix="/api/v1", tags=["health"])

app.include_router(posts.router, prefix="/api/v1/posts", tags=["posts"])
app.include_router(profile.router, prefix="/api/v1/profile", tags=["profile"])