"""Pydantic request/response models for the API."""

from pydantic import BaseModel


class NoteCreate(BaseModel):
    title: str
    content: str


class NoteOut(BaseModel):
    id: int
    title: str
    content: str
    summary: str
    created_at: str


class SummaryOut(BaseModel):
    summary: str
