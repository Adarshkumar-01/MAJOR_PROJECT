from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database.db import Base, engine, SessionLocal
from .models import User, Concept, Submission, Mastery
from .routes.auth_routes import router as auth_router
from .routes.concept_routes import router as concept_router
from .routes.learning_routes import router as learning_router
from .services.seed_service import seed_concepts
from .routes.submission_routes import router as submission_router
from .routes.progress_routes import router as progress_router
from .routes.analytics_routes import router as analytics_router
from .routes.unlock_routes import router as unlock_router
from .routes.badge_routes import router as badge_router
from .routes.adaptive_routes import router as adaptive_router
from .routes.analytics_routes import router as analytics_router
from .routes.question_routes import router as question_router
from .routes.teaching_routes import router as teaching_router
from .routes.learning_path_routes import router as learning_path_router
from .routes.dashboard_routes import router as dashboard_router
from .routes.leaderboard_routes import router as leaderboard_router
from .routes.analytics_routes import router as analytics_router
from .routes.skill_graph_routes import router as skill_graph_router
from .routes.explain_route import router as explain_router
from .routes.analysis_routes import router as analysis_router
from .routes.ai_review_routes import router as ai_review_router
from .routes.plagiarism_routes import router as plagiarism_router
from .routes.submission_ai_routes import router as submission_ai_router
from .routes.submission_analysis_routes import router as submission_analysis_router
from .routes.submission_optimization_routes import router as submission_optimization_router
from .routes.submission_plagiarism_routes import router as submission_plagiarism_router
from .routes.blockchain_routes import router as blockchain_router


# Create all database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Adaptive Tutor API",
    description="API for adaptive learning platform",
    version="1.0.0"
)

app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

# Startup event to seed database
@app.on_event("startup")
def startup_seed():
    """Seed the database with initial data on application startup."""
    db = SessionLocal()
    try:
        seed_concepts(db)
    finally:
        db.close()


# Include routers
app.include_router(auth_router)
app.include_router(concept_router)
app.include_router(learning_router)
app.include_router(submission_router)
app.include_router(progress_router)
app.include_router(analytics_router)
app.include_router(unlock_router)
app.include_router(badge_router)
app.include_router(adaptive_router)
app.include_router(analytics_router)
app.include_router(question_router)
app.include_router(teaching_router)
app.include_router(learning_path_router)
app.include_router(dashboard_router)
app.include_router(leaderboard_router)
app.include_router(analytics_router)
app.include_router(skill_graph_router)
app.include_router(explain_router)
app.include_router(analysis_router)
app.include_router(ai_review_router)
app.include_router(plagiarism_router)
app.include_router(submission_ai_router)
app.include_router(submission_analysis_router)
app.include_router(submission_optimization_router)
app.include_router(submission_plagiarism_router)
app.include_router(blockchain_router)



@app.get("/health")
async def health_check():
    """Health check endpoint to verify API is running."""
    return {"status": "running"}
