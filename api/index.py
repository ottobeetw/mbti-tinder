"""
Vercel entry point for MBTI Tinder
"""
from app.main import app

# Vercel requires this handler
handler = app
