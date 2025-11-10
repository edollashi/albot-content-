"""
DiasporaHub API Routes - Historical Content
"""
from fastapi import APIRouter, HTTPException
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List
import os

mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'albot_edu')]

router = APIRouter(prefix="/school/diaspora", tags=["DiasporaHub"])


@router.get("/historical-figures")
async def get_historical_figures():
    """Get all Albanian historical figures"""
    try:
        figures = await db.historical_figures.find({}, {"_id": 0}).to_list(length=100)
        return figures
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/historical-figures/{figure_id}")
async def get_historical_figure(figure_id: str):
    """Get specific historical figure"""
    try:
        figure = await db.historical_figures.find_one({"id": figure_id})
        if not figure:
            raise HTTPException(status_code=404, detail="Figure not found")
        return figure
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history-timeline")
async def get_history_timeline():
    """Get Albanian history timeline"""
    try:
        timeline = await db.history_timeline.find({}, {"_id": 0}).to_list(length=100)
        return timeline
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/cultural-heritage")
async def get_cultural_heritage():
    """Get Albanian cultural heritage"""
    try:
        heritage = await db.cultural_heritage.find({}, {"_id": 0}).to_list(length=100)
        return heritage
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/albanian-books")
async def get_albanian_books():
    """Get famous Albanian books"""
    try:
        books = await db.albanian_books.find({}, {"_id": 0}).to_list(length=100)
        return books
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/albanian-books/{book_id}")
async def get_albanian_book(book_id: str):
    """Get specific Albanian book"""
    try:
        book = await db.albanian_books.find_one({"id": book_id})
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        return book
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
