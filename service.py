from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_fraud_reports(
    request: Request,
    db: Session,
):

    query = db.query(models.FraudReports)

    fraud_reports_all = query.all()
    fraud_reports_all = (
        [new_data.to_dict() for new_data in fraud_reports_all]
        if fraud_reports_all
        else fraud_reports_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_reports_all": fraud_reports_all},
    }
    return res


async def get_product_certifications(
    request: Request,
    db: Session,
):

    query = db.query(models.ProductCertifications)

    product_certifications_all = query.all()
    product_certifications_all = (
        [new_data.to_dict() for new_data in product_certifications_all]
        if product_certifications_all
        else product_certifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_certifications_all": product_certifications_all},
    }
    return res


async def get_ai_match_results(
    request: Request,
    db: Session,
):

    query = db.query(models.AiMatchResults)

    ai_match_results_all = query.all()
    ai_match_results_all = (
        [new_data.to_dict() for new_data in ai_match_results_all]
        if ai_match_results_all
        else ai_match_results_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_results_all": ai_match_results_all},
    }
    return res


async def get_ai_match_results_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiMatchResults)
    query = query.filter(and_(models.AiMatchResults.id == id))

    ai_match_results_one = query.first()

    ai_match_results_one = (
        (
            ai_match_results_one.to_dict()
            if hasattr(ai_match_results_one, "to_dict")
            else vars(ai_match_results_one)
        )
        if ai_match_results_one
        else ai_match_results_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_results_one": ai_match_results_one},
    }
    return res


async def get_supported_languages(
    request: Request,
    db: Session,
):

    query = db.query(models.SupportedLanguages)

    supported_languages_all = query.all()
    supported_languages_all = (
        [new_data.to_dict() for new_data in supported_languages_all]
        if supported_languages_all
        else supported_languages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"supported_languages_all": supported_languages_all},
    }
    return res


async def get_product_ai_tags(
    request: Request,
    db: Session,
):

    query = db.query(models.ProductAiTags)

    product_ai_tags_all = query.all()
    product_ai_tags_all = (
        [new_data.to_dict() for new_data in product_ai_tags_all]
        if product_ai_tags_all
        else product_ai_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_ai_tags_all": product_ai_tags_all},
    }
    return res


async def get_products(
    request: Request,
    db: Session,
):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_messages(
    request: Request,
    db: Session,
):

    query = db.query(models.Messages)

    messages_all = query.all()
    messages_all = (
        [new_data.to_dict() for new_data in messages_all]
        if messages_all
        else messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_all": messages_all},
    }
    return res


async def get_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    company_id: Union[int, float] = raw_data.company_id
    name: str = raw_data.name
    description: str = raw_data.description
    hs_code: str = raw_data.hs_code
    category: str = raw_data.category
    subcategory: str = raw_data.subcategory
    moq: Union[int, float] = raw_data.moq
    price_min: float = raw_data.price_min
    price_max: float = raw_data.price_max
    currency: str = raw_data.currency
    lead_time_days: Union[int, float] = raw_data.lead_time_days
    status: str = raw_data.status
    ai_generated_description: str = raw_data.ai_generated_description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "moq": moq,
        "name": name,
        "status": status,
        "hs_code": hs_code,
        "category": category,
        "currency": currency,
        "price_max": price_max,
        "price_min": price_min,
        "company_id": company_id,
        "description": description,
        "subcategory": subcategory,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "lead_time_days": lead_time_days,
        "ai_generated_description": ai_generated_description,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def get_messages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    messages_one = query.first()

    messages_one = (
        (
            messages_one.to_dict()
            if hasattr(messages_one, "to_dict")
            else vars(messages_one)
        )
        if messages_one
        else messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_one": messages_one},
    }
    return res


async def post_ai_match_results(
    request: Request,
    db: Session,
    raw_data: schemas.PostAiMatchResults,
):
    query_id: Union[int, float] = raw_data.query_id
    matched_company_id: Union[int, float] = raw_data.matched_company_id
    match_score: float = raw_data.match_score
    match_rank: Union[int, float] = raw_data.match_rank
    match_reason: str = raw_data.match_reason
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "query_id": query_id,
        "match_rank": match_rank,
        "match_score": match_score,
        "match_reason": match_reason,
        "created_at_dt": created_at_dt,
        "matched_company_id": matched_company_id,
    }
    new_ai_match_results = models.AiMatchResults(**record_to_be_added)
    db.add(new_ai_match_results)
    db.commit()
    db.refresh(new_ai_match_results)
    ai_match_results_inserted_record = new_ai_match_results.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_results_inserted_record": ai_match_results_inserted_record},
    }
    return res


async def put_ai_match_results_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAiMatchResultsId,
):
    id: str = raw_data.id
    query_id: Union[int, float] = raw_data.query_id
    matched_company_id: Union[int, float] = raw_data.matched_company_id
    match_score: float = raw_data.match_score
    match_rank: Union[int, float] = raw_data.match_rank
    match_reason: str = raw_data.match_reason
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AiMatchResults)
    query = query.filter(and_(models.AiMatchResults.id == id))
    ai_match_results_edited_record = query.first()

    if ai_match_results_edited_record:
        for key, value in {
            "id": id,
            "query_id": query_id,
            "match_rank": match_rank,
            "match_score": match_score,
            "match_reason": match_reason,
            "created_at_dt": created_at_dt,
            "matched_company_id": matched_company_id,
        }.items():
            setattr(ai_match_results_edited_record, key, value)

        db.commit()

        db.refresh(ai_match_results_edited_record)

        ai_match_results_edited_record = (
            ai_match_results_edited_record.to_dict()
            if hasattr(ai_match_results_edited_record, "to_dict")
            else vars(ai_match_results_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_results_edited_record": ai_match_results_edited_record},
    }
    return res


async def delete_ai_match_results_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiMatchResults)
    query = query.filter(and_(models.AiMatchResults.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_match_results_deleted = record_to_delete.to_dict()
    else:
        ai_match_results_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_results_deleted": ai_match_results_deleted},
    }
    return res


async def get_fraud_reports_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FraudReports)
    query = query.filter(and_(models.FraudReports.id == id))

    fraud_reports_one = query.first()

    fraud_reports_one = (
        (
            fraud_reports_one.to_dict()
            if hasattr(fraud_reports_one, "to_dict")
            else vars(fraud_reports_one)
        )
        if fraud_reports_one
        else fraud_reports_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_reports_one": fraud_reports_one},
    }
    return res


async def post_fraud_reports(
    request: Request,
    db: Session,
    raw_data: schemas.PostFraudReports,
):
    reported_by_user_id: Union[int, float] = raw_data.reported_by_user_id
    reported_company_id: Union[int, float] = raw_data.reported_company_id
    reported_user_id: Union[int, float] = raw_data.reported_user_id
    report_reason: str = raw_data.report_reason
    description: str = raw_data.description
    evidence_url: str = raw_data.evidence_url
    status: str = raw_data.status
    reviewed_by_user_id: Union[int, float] = raw_data.reviewed_by_user_id
    reviewed_at_dt: str = convert_to_datetime(raw_data.reviewed_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "description": description,
        "evidence_url": evidence_url,
        "created_at_dt": created_at_dt,
        "report_reason": report_reason,
        "reviewed_at_dt": reviewed_at_dt,
        "reported_user_id": reported_user_id,
        "reported_by_user_id": reported_by_user_id,
        "reported_company_id": reported_company_id,
        "reviewed_by_user_id": reviewed_by_user_id,
    }
    new_fraud_reports = models.FraudReports(**record_to_be_added)
    db.add(new_fraud_reports)
    db.commit()
    db.refresh(new_fraud_reports)
    fraud_reports_inserted_record = new_fraud_reports.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_reports_inserted_record": fraud_reports_inserted_record},
    }
    return res


async def put_fraud_reports_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFraudReportsId,
):
    id: str = raw_data.id
    reported_by_user_id: Union[int, float] = raw_data.reported_by_user_id
    reported_company_id: Union[int, float] = raw_data.reported_company_id
    reported_user_id: Union[int, float] = raw_data.reported_user_id
    report_reason: str = raw_data.report_reason
    description: str = raw_data.description
    evidence_url: str = raw_data.evidence_url
    status: str = raw_data.status
    reviewed_by_user_id: Union[int, float] = raw_data.reviewed_by_user_id
    reviewed_at_dt: str = convert_to_datetime(raw_data.reviewed_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.FraudReports)
    query = query.filter(and_(models.FraudReports.id == id))
    fraud_reports_edited_record = query.first()

    if fraud_reports_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "description": description,
            "evidence_url": evidence_url,
            "created_at_dt": created_at_dt,
            "report_reason": report_reason,
            "reviewed_at_dt": reviewed_at_dt,
            "reported_user_id": reported_user_id,
            "reported_by_user_id": reported_by_user_id,
            "reported_company_id": reported_company_id,
            "reviewed_by_user_id": reviewed_by_user_id,
        }.items():
            setattr(fraud_reports_edited_record, key, value)

        db.commit()

        db.refresh(fraud_reports_edited_record)

        fraud_reports_edited_record = (
            fraud_reports_edited_record.to_dict()
            if hasattr(fraud_reports_edited_record, "to_dict")
            else vars(fraud_reports_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_reports_edited_record": fraud_reports_edited_record},
    }
    return res


async def delete_fraud_reports_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FraudReports)
    query = query.filter(and_(models.FraudReports.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        fraud_reports_deleted = record_to_delete.to_dict()
    else:
        fraud_reports_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_reports_deleted": fraud_reports_deleted},
    }
    return res


async def get_product_certifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductCertifications)
    query = query.filter(and_(models.ProductCertifications.id == id))

    product_certifications_one = query.first()

    product_certifications_one = (
        (
            product_certifications_one.to_dict()
            if hasattr(product_certifications_one, "to_dict")
            else vars(product_certifications_one)
        )
        if product_certifications_one
        else product_certifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_certifications_one": product_certifications_one},
    }
    return res


async def post_product_certifications(
    request: Request,
    db: Session,
    raw_data: schemas.PostProductCertifications,
):
    product_id: Union[int, float] = raw_data.product_id
    certification_name: str = raw_data.certification_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "product_id": product_id,
        "created_at_dt": created_at_dt,
        "certification_name": certification_name,
    }
    new_product_certifications = models.ProductCertifications(**record_to_be_added)
    db.add(new_product_certifications)
    db.commit()
    db.refresh(new_product_certifications)
    product_certifications_inserted_record = new_product_certifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "product_certifications_inserted_record": product_certifications_inserted_record
        },
    }
    return res


async def put_product_certifications_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductCertificationsId,
):
    id: str = raw_data.id
    product_id: Union[int, float] = raw_data.product_id
    certification_name: str = raw_data.certification_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProductCertifications)
    query = query.filter(and_(models.ProductCertifications.id == id))
    product_certifications_edited_record = query.first()

    if product_certifications_edited_record:
        for key, value in {
            "id": id,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
            "certification_name": certification_name,
        }.items():
            setattr(product_certifications_edited_record, key, value)

        db.commit()

        db.refresh(product_certifications_edited_record)

        product_certifications_edited_record = (
            product_certifications_edited_record.to_dict()
            if hasattr(product_certifications_edited_record, "to_dict")
            else vars(product_certifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "product_certifications_edited_record": product_certifications_edited_record
        },
    }
    return res


async def delete_product_certifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductCertifications)
    query = query.filter(and_(models.ProductCertifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_certifications_deleted = record_to_delete.to_dict()
    else:
        product_certifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_certifications_deleted": product_certifications_deleted},
    }
    return res


async def get_product_ai_tags_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductAiTags)
    query = query.filter(and_(models.ProductAiTags.id == id))

    product_ai_tags_one = query.first()

    product_ai_tags_one = (
        (
            product_ai_tags_one.to_dict()
            if hasattr(product_ai_tags_one, "to_dict")
            else vars(product_ai_tags_one)
        )
        if product_ai_tags_one
        else product_ai_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_ai_tags_one": product_ai_tags_one},
    }
    return res


async def post_product_ai_tags(
    request: Request,
    db: Session,
    raw_data: schemas.PostProductAiTags,
):
    product_id: Union[int, float] = raw_data.product_id
    tag: str = raw_data.tag
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "tag": tag,
        "product_id": product_id,
        "created_at_dt": created_at_dt,
    }
    new_product_ai_tags = models.ProductAiTags(**record_to_be_added)
    db.add(new_product_ai_tags)
    db.commit()
    db.refresh(new_product_ai_tags)
    product_ai_tags_inserted_record = new_product_ai_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_ai_tags_inserted_record": product_ai_tags_inserted_record},
    }
    return res


async def put_product_ai_tags_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductAiTagsId,
):
    id: str = raw_data.id
    product_id: Union[int, float] = raw_data.product_id
    tag: str = raw_data.tag
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProductAiTags)
    query = query.filter(and_(models.ProductAiTags.id == id))
    product_ai_tags_edited_record = query.first()

    if product_ai_tags_edited_record:
        for key, value in {
            "id": id,
            "tag": tag,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(product_ai_tags_edited_record, key, value)

        db.commit()

        db.refresh(product_ai_tags_edited_record)

        product_ai_tags_edited_record = (
            product_ai_tags_edited_record.to_dict()
            if hasattr(product_ai_tags_edited_record, "to_dict")
            else vars(product_ai_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_ai_tags_edited_record": product_ai_tags_edited_record},
    }
    return res


async def delete_product_ai_tags_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductAiTags)
    query = query.filter(and_(models.ProductAiTags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_ai_tags_deleted = record_to_delete.to_dict()
    else:
        product_ai_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_ai_tags_deleted": product_ai_tags_deleted},
    }
    return res


async def get_supported_languages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SupportedLanguages)
    query = query.filter(and_(models.SupportedLanguages.id == id))

    supported_languages_one = query.first()

    supported_languages_one = (
        (
            supported_languages_one.to_dict()
            if hasattr(supported_languages_one, "to_dict")
            else vars(supported_languages_one)
        )
        if supported_languages_one
        else supported_languages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"supported_languages_one": supported_languages_one},
    }
    return res


async def get_rfqs(
    request: Request,
    db: Session,
):

    query = db.query(models.Rfqs)

    rfqs_all = query.all()
    rfqs_all = [new_data.to_dict() for new_data in rfqs_all] if rfqs_all else rfqs_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfqs_all": rfqs_all},
    }
    return res


async def get_conversation_participants(
    request: Request,
    db: Session,
):

    query = db.query(models.ConversationParticipants)

    conversation_participants_all = query.all()
    conversation_participants_all = (
        [new_data.to_dict() for new_data in conversation_participants_all]
        if conversation_participants_all
        else conversation_participants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversation_participants_all": conversation_participants_all},
    }
    return res


async def post_supported_languages(
    request: Request,
    db: Session,
    raw_data: schemas.PostSupportedLanguages,
):
    language_code: str = raw_data.language_code
    language_name: str = raw_data.language_name
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_active": is_active,
        "created_at_dt": created_at_dt,
        "language_code": language_code,
        "language_name": language_name,
    }
    new_supported_languages = models.SupportedLanguages(**record_to_be_added)
    db.add(new_supported_languages)
    db.commit()
    db.refresh(new_supported_languages)
    supported_languages_inserted_record = new_supported_languages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "supported_languages_inserted_record": supported_languages_inserted_record
        },
    }
    return res


async def get_conversation_participants_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ConversationParticipants)
    query = query.filter(and_(models.ConversationParticipants.id == id))

    conversation_participants_one = query.first()

    conversation_participants_one = (
        (
            conversation_participants_one.to_dict()
            if hasattr(conversation_participants_one, "to_dict")
            else vars(conversation_participants_one)
        )
        if conversation_participants_one
        else conversation_participants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversation_participants_one": conversation_participants_one},
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: str = raw_data.id
    company_id: Union[int, float] = raw_data.company_id
    name: str = raw_data.name
    description: str = raw_data.description
    hs_code: str = raw_data.hs_code
    category: str = raw_data.category
    subcategory: str = raw_data.subcategory
    moq: Union[int, float] = raw_data.moq
    price_min: float = raw_data.price_min
    price_max: float = raw_data.price_max
    currency: str = raw_data.currency
    lead_time_days: Union[int, float] = raw_data.lead_time_days
    status: str = raw_data.status
    ai_generated_description: str = raw_data.ai_generated_description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "moq": moq,
            "name": name,
            "status": status,
            "hs_code": hs_code,
            "category": category,
            "currency": currency,
            "price_max": price_max,
            "price_min": price_min,
            "company_id": company_id,
            "description": description,
            "subcategory": subcategory,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "lead_time_days": lead_time_days,
            "ai_generated_description": ai_generated_description,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()

        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def post_messages(
    request: Request,
    db: Session,
    raw_data: schemas.PostMessages,
):
    conversation_id: Union[int, float] = raw_data.conversation_id
    sender_user_id: Union[int, float] = raw_data.sender_user_id
    receiver_user_id: Union[int, float] = raw_data.receiver_user_id
    rfq_id: Union[int, float] = raw_data.rfq_id
    content: str = raw_data.content
    original_language: str = raw_data.original_language
    translated_content: str = raw_data.translated_content
    is_ai_suggested: Union[int, float] = raw_data.is_ai_suggested
    is_read: Union[int, float] = raw_data.is_read
    attachment_url: str = raw_data.attachment_url
    attachment_type: str = raw_data.attachment_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "rfq_id": rfq_id,
        "content": content,
        "is_read": is_read,
        "created_at_dt": created_at_dt,
        "attachment_url": attachment_url,
        "sender_user_id": sender_user_id,
        "attachment_type": attachment_type,
        "conversation_id": conversation_id,
        "is_ai_suggested": is_ai_suggested,
        "receiver_user_id": receiver_user_id,
        "original_language": original_language,
        "translated_content": translated_content,
    }
    new_messages = models.Messages(**record_to_be_added)
    db.add(new_messages)
    db.commit()
    db.refresh(new_messages)
    messages_inserted_record = new_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_inserted_record": messages_inserted_record},
    }
    return res


async def get_rfq_responses(
    request: Request,
    db: Session,
):

    query = db.query(models.RfqResponses)

    rfq_responses_all = query.all()
    rfq_responses_all = (
        [new_data.to_dict() for new_data in rfq_responses_all]
        if rfq_responses_all
        else rfq_responses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_responses_all": rfq_responses_all},
    }
    return res


async def get_rfq_responses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RfqResponses)
    query = query.filter(and_(models.RfqResponses.id == id))

    rfq_responses_one = query.first()

    rfq_responses_one = (
        (
            rfq_responses_one.to_dict()
            if hasattr(rfq_responses_one, "to_dict")
            else vars(rfq_responses_one)
        )
        if rfq_responses_one
        else rfq_responses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_responses_one": rfq_responses_one},
    }
    return res


async def put_messages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMessagesId,
):
    id: str = raw_data.id
    conversation_id: Union[int, float] = raw_data.conversation_id
    sender_user_id: Union[int, float] = raw_data.sender_user_id
    receiver_user_id: Union[int, float] = raw_data.receiver_user_id
    rfq_id: Union[int, float] = raw_data.rfq_id
    content: str = raw_data.content
    original_language: str = raw_data.original_language
    translated_content: str = raw_data.translated_content
    is_ai_suggested: Union[int, float] = raw_data.is_ai_suggested
    is_read: Union[int, float] = raw_data.is_read
    attachment_url: str = raw_data.attachment_url
    attachment_type: str = raw_data.attachment_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))
    messages_edited_record = query.first()

    if messages_edited_record:
        for key, value in {
            "id": id,
            "rfq_id": rfq_id,
            "content": content,
            "is_read": is_read,
            "created_at_dt": created_at_dt,
            "attachment_url": attachment_url,
            "sender_user_id": sender_user_id,
            "attachment_type": attachment_type,
            "conversation_id": conversation_id,
            "is_ai_suggested": is_ai_suggested,
            "receiver_user_id": receiver_user_id,
            "original_language": original_language,
            "translated_content": translated_content,
        }.items():
            setattr(messages_edited_record, key, value)

        db.commit()

        db.refresh(messages_edited_record)

        messages_edited_record = (
            messages_edited_record.to_dict()
            if hasattr(messages_edited_record, "to_dict")
            else vars(messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_edited_record": messages_edited_record},
    }
    return res


async def get_market_demand_signals(
    request: Request,
    db: Session,
):

    query = db.query(models.MarketDemandSignals)

    market_demand_signals_all = query.all()
    market_demand_signals_all = (
        [new_data.to_dict() for new_data in market_demand_signals_all]
        if market_demand_signals_all
        else market_demand_signals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"market_demand_signals_all": market_demand_signals_all},
    }
    return res


async def post_conversation_participants(
    request: Request,
    db: Session,
    raw_data: schemas.PostConversationParticipants,
):
    conversation_id: Union[int, float] = raw_data.conversation_id
    user_id: Union[int, float] = raw_data.user_id
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "joined_at_dt": joined_at_dt,
        "conversation_id": conversation_id,
    }
    new_conversation_participants = models.ConversationParticipants(
        **record_to_be_added
    )
    db.add(new_conversation_participants)
    db.commit()
    db.refresh(new_conversation_participants)
    conversation_participants_inserted_record = new_conversation_participants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "conversation_participants_inserted_record": conversation_participants_inserted_record
        },
    }
    return res


async def put_conversation_participants_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutConversationParticipantsId,
):
    id: str = raw_data.id
    conversation_id: Union[int, float] = raw_data.conversation_id
    user_id: Union[int, float] = raw_data.user_id
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    query = db.query(models.ConversationParticipants)
    query = query.filter(and_(models.ConversationParticipants.id == id))
    conversation_participants_edited_record = query.first()

    if conversation_participants_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "joined_at_dt": joined_at_dt,
            "conversation_id": conversation_id,
        }.items():
            setattr(conversation_participants_edited_record, key, value)

        db.commit()

        db.refresh(conversation_participants_edited_record)

        conversation_participants_edited_record = (
            conversation_participants_edited_record.to_dict()
            if hasattr(conversation_participants_edited_record, "to_dict")
            else vars(conversation_participants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "conversation_participants_edited_record": conversation_participants_edited_record
        },
    }
    return res


async def delete_conversation_participants_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ConversationParticipants)
    query = query.filter(and_(models.ConversationParticipants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        conversation_participants_deleted = record_to_delete.to_dict()
    else:
        conversation_participants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "conversation_participants_deleted": conversation_participants_deleted
        },
    }
    return res


async def put_supported_languages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSupportedLanguagesId,
):
    id: str = raw_data.id
    language_code: str = raw_data.language_code
    language_name: str = raw_data.language_name
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SupportedLanguages)
    query = query.filter(and_(models.SupportedLanguages.id == id))
    supported_languages_edited_record = query.first()

    if supported_languages_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "created_at_dt": created_at_dt,
            "language_code": language_code,
            "language_name": language_name,
        }.items():
            setattr(supported_languages_edited_record, key, value)

        db.commit()

        db.refresh(supported_languages_edited_record)

        supported_languages_edited_record = (
            supported_languages_edited_record.to_dict()
            if hasattr(supported_languages_edited_record, "to_dict")
            else vars(supported_languages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "supported_languages_edited_record": supported_languages_edited_record
        },
    }
    return res


async def delete_supported_languages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SupportedLanguages)
    query = query.filter(and_(models.SupportedLanguages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        supported_languages_deleted = record_to_delete.to_dict()
    else:
        supported_languages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"supported_languages_deleted": supported_languages_deleted},
    }
    return res


async def delete_messages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        messages_deleted = record_to_delete.to_dict()
    else:
        messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_deleted": messages_deleted},
    }
    return res


async def get_market_demand_signals_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MarketDemandSignals)
    query = query.filter(and_(models.MarketDemandSignals.id == id))

    market_demand_signals_one = query.first()

    market_demand_signals_one = (
        (
            market_demand_signals_one.to_dict()
            if hasattr(market_demand_signals_one, "to_dict")
            else vars(market_demand_signals_one)
        )
        if market_demand_signals_one
        else market_demand_signals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"market_demand_signals_one": market_demand_signals_one},
    }
    return res


async def post_market_demand_signals(
    request: Request,
    db: Session,
    raw_data: schemas.PostMarketDemandSignals,
):
    product_category: str = raw_data.product_category
    region: str = raw_data.region
    signal_date: str = convert_to_datetime(raw_data.signal_date)
    demand_index: float = raw_data.demand_index
    rfq_volume: Union[int, float] = raw_data.rfq_volume
    avg_target_price: float = raw_data.avg_target_price
    currency: str = raw_data.currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "region": region,
        "currency": currency,
        "rfq_volume": rfq_volume,
        "signal_date": signal_date,
        "demand_index": demand_index,
        "created_at_dt": created_at_dt,
        "avg_target_price": avg_target_price,
        "product_category": product_category,
    }
    new_market_demand_signals = models.MarketDemandSignals(**record_to_be_added)
    db.add(new_market_demand_signals)
    db.commit()
    db.refresh(new_market_demand_signals)
    market_demand_signals_inserted_record = new_market_demand_signals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "market_demand_signals_inserted_record": market_demand_signals_inserted_record
        },
    }
    return res


async def put_market_demand_signals_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMarketDemandSignalsId,
):
    id: str = raw_data.id
    product_category: str = raw_data.product_category
    region: str = raw_data.region
    signal_date: str = convert_to_datetime(raw_data.signal_date)
    demand_index: float = raw_data.demand_index
    rfq_volume: Union[int, float] = raw_data.rfq_volume
    avg_target_price: float = raw_data.avg_target_price
    currency: str = raw_data.currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MarketDemandSignals)
    query = query.filter(and_(models.MarketDemandSignals.id == id))
    market_demand_signals_edited_record = query.first()

    if market_demand_signals_edited_record:
        for key, value in {
            "id": id,
            "region": region,
            "currency": currency,
            "rfq_volume": rfq_volume,
            "signal_date": signal_date,
            "demand_index": demand_index,
            "created_at_dt": created_at_dt,
            "avg_target_price": avg_target_price,
            "product_category": product_category,
        }.items():
            setattr(market_demand_signals_edited_record, key, value)

        db.commit()

        db.refresh(market_demand_signals_edited_record)

        market_demand_signals_edited_record = (
            market_demand_signals_edited_record.to_dict()
            if hasattr(market_demand_signals_edited_record, "to_dict")
            else vars(market_demand_signals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "market_demand_signals_edited_record": market_demand_signals_edited_record
        },
    }
    return res


async def get_rfqs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Rfqs)
    query = query.filter(and_(models.Rfqs.id == id))

    rfqs_one = query.first()

    rfqs_one = (
        (rfqs_one.to_dict() if hasattr(rfqs_one, "to_dict") else vars(rfqs_one))
        if rfqs_one
        else rfqs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfqs_one": rfqs_one},
    }
    return res


async def post_rfqs(
    request: Request,
    db: Session,
    raw_data: schemas.PostRfqs,
):
    requester_company_id: Union[int, float] = raw_data.requester_company_id
    created_by_user_id: Union[int, float] = raw_data.created_by_user_id
    product_name: str = raw_data.product_name
    description: str = raw_data.description
    quantity: Union[int, float] = raw_data.quantity
    target_price: float = raw_data.target_price
    currency: str = raw_data.currency
    incoterm: str = raw_data.incoterm
    destination_country: str = raw_data.destination_country
    urgency_level: str = raw_data.urgency_level
    status: str = raw_data.status
    deadline_dt: str = convert_to_datetime(raw_data.deadline_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "currency": currency,
        "incoterm": incoterm,
        "quantity": quantity,
        "deadline_dt": deadline_dt,
        "description": description,
        "product_name": product_name,
        "target_price": target_price,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "urgency_level": urgency_level,
        "created_by_user_id": created_by_user_id,
        "destination_country": destination_country,
        "requester_company_id": requester_company_id,
    }
    new_rfqs = models.Rfqs(**record_to_be_added)
    db.add(new_rfqs)
    db.commit()
    db.refresh(new_rfqs)
    rfqs_inserted_record = new_rfqs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfqs_inserted_record": rfqs_inserted_record},
    }
    return res


async def put_rfqs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRfqsId,
):
    id: str = raw_data.id
    requester_company_id: Union[int, float] = raw_data.requester_company_id
    created_by_user_id: Union[int, float] = raw_data.created_by_user_id
    product_name: str = raw_data.product_name
    description: str = raw_data.description
    quantity: Union[int, float] = raw_data.quantity
    target_price: float = raw_data.target_price
    currency: str = raw_data.currency
    incoterm: str = raw_data.incoterm
    destination_country: str = raw_data.destination_country
    urgency_level: str = raw_data.urgency_level
    status: str = raw_data.status
    deadline_dt: str = convert_to_datetime(raw_data.deadline_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Rfqs)
    query = query.filter(and_(models.Rfqs.id == id))
    rfqs_edited_record = query.first()

    if rfqs_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "currency": currency,
            "incoterm": incoterm,
            "quantity": quantity,
            "deadline_dt": deadline_dt,
            "description": description,
            "product_name": product_name,
            "target_price": target_price,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "urgency_level": urgency_level,
            "created_by_user_id": created_by_user_id,
            "destination_country": destination_country,
            "requester_company_id": requester_company_id,
        }.items():
            setattr(rfqs_edited_record, key, value)

        db.commit()

        db.refresh(rfqs_edited_record)

        rfqs_edited_record = (
            rfqs_edited_record.to_dict()
            if hasattr(rfqs_edited_record, "to_dict")
            else vars(rfqs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfqs_edited_record": rfqs_edited_record},
    }
    return res


async def delete_rfqs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Rfqs)
    query = query.filter(and_(models.Rfqs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rfqs_deleted = record_to_delete.to_dict()
    else:
        rfqs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfqs_deleted": rfqs_deleted},
    }
    return res


async def delete_market_demand_signals_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MarketDemandSignals)
    query = query.filter(and_(models.MarketDemandSignals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        market_demand_signals_deleted = record_to_delete.to_dict()
    else:
        market_demand_signals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"market_demand_signals_deleted": market_demand_signals_deleted},
    }
    return res


async def get_company_certifications(
    request: Request,
    db: Session,
):

    query = db.query(models.CompanyCertifications)

    company_certifications_all = query.all()
    company_certifications_all = (
        [new_data.to_dict() for new_data in company_certifications_all]
        if company_certifications_all
        else company_certifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_certifications_all": company_certifications_all},
    }
    return res


async def get_company_certifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CompanyCertifications)
    query = query.filter(and_(models.CompanyCertifications.id == id))

    company_certifications_one = query.first()

    company_certifications_one = (
        (
            company_certifications_one.to_dict()
            if hasattr(company_certifications_one, "to_dict")
            else vars(company_certifications_one)
        )
        if company_certifications_one
        else company_certifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_certifications_one": company_certifications_one},
    }
    return res


async def post_company_certifications(
    request: Request,
    db: Session,
    raw_data: schemas.PostCompanyCertifications,
):
    company_id: Union[int, float] = raw_data.company_id
    certification_name: str = raw_data.certification_name
    issued_by: str = raw_data.issued_by
    issue_date: str = convert_to_datetime(raw_data.issue_date)
    expiry_date: str = convert_to_datetime(raw_data.expiry_date)
    document_url: str = raw_data.document_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "issued_by": issued_by,
        "company_id": company_id,
        "issue_date": issue_date,
        "expiry_date": expiry_date,
        "document_url": document_url,
        "created_at_dt": created_at_dt,
        "certification_name": certification_name,
    }
    new_company_certifications = models.CompanyCertifications(**record_to_be_added)
    db.add(new_company_certifications)
    db.commit()
    db.refresh(new_company_certifications)
    company_certifications_inserted_record = new_company_certifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "company_certifications_inserted_record": company_certifications_inserted_record
        },
    }
    return res


async def get_product_images(
    request: Request,
    db: Session,
):

    query = db.query(models.ProductImages)

    product_images_all = query.all()
    product_images_all = (
        [new_data.to_dict() for new_data in product_images_all]
        if product_images_all
        else product_images_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_all": product_images_all},
    }
    return res


async def get_companies(
    request: Request,
    db: Session,
):

    query = db.query(models.Companies)

    companies_all = query.all()
    companies_all = (
        [new_data.to_dict() for new_data in companies_all]
        if companies_all
        else companies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_all": companies_all},
    }
    return res


async def get_companies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.id == id))

    companies_one = query.first()

    companies_one = (
        (
            companies_one.to_dict()
            if hasattr(companies_one, "to_dict")
            else vars(companies_one)
        )
        if companies_one
        else companies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_one": companies_one},
    }
    return res


async def post_companies(
    request: Request,
    db: Session,
    raw_data: schemas.PostCompanies,
):
    user_id: Union[int, float] = raw_data.user_id
    legal_name: str = raw_data.legal_name
    trade_name: str = raw_data.trade_name
    country: str = raw_data.country
    industry_category: str = raw_data.industry_category
    verification_status: str = raw_data.verification_status
    trust_score: Union[int, float] = raw_data.trust_score
    description: str = raw_data.description
    website: str = raw_data.website
    founded_year: Union[int, float] = raw_data.founded_year
    employee_count: str = raw_data.employee_count
    annual_revenue_range: str = raw_data.annual_revenue_range
    logo_url: str = raw_data.logo_url
    banner_url: str = raw_data.banner_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "country": country,
        "user_id": user_id,
        "website": website,
        "logo_url": logo_url,
        "banner_url": banner_url,
        "legal_name": legal_name,
        "trade_name": trade_name,
        "description": description,
        "trust_score": trust_score,
        "founded_year": founded_year,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "employee_count": employee_count,
        "industry_category": industry_category,
        "verification_status": verification_status,
        "annual_revenue_range": annual_revenue_range,
    }
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_inserted_record": companies_inserted_record},
    }
    return res


async def put_companies_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCompaniesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    legal_name: str = raw_data.legal_name
    trade_name: str = raw_data.trade_name
    country: str = raw_data.country
    industry_category: str = raw_data.industry_category
    verification_status: str = raw_data.verification_status
    trust_score: Union[int, float] = raw_data.trust_score
    description: str = raw_data.description
    website: str = raw_data.website
    founded_year: Union[int, float] = raw_data.founded_year
    employee_count: str = raw_data.employee_count
    annual_revenue_range: str = raw_data.annual_revenue_range
    logo_url: str = raw_data.logo_url
    banner_url: str = raw_data.banner_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.id == id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "id": id,
            "country": country,
            "user_id": user_id,
            "website": website,
            "logo_url": logo_url,
            "banner_url": banner_url,
            "legal_name": legal_name,
            "trade_name": trade_name,
            "description": description,
            "trust_score": trust_score,
            "founded_year": founded_year,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "employee_count": employee_count,
            "industry_category": industry_category,
            "verification_status": verification_status,
            "annual_revenue_range": annual_revenue_range,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()

        db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_edited_record": companies_edited_record},
    }
    return res


async def post_rfq_responses(
    request: Request,
    db: Session,
    raw_data: schemas.PostRfqResponses,
):
    rfq_id: Union[int, float] = raw_data.rfq_id
    supplier_company_id: Union[int, float] = raw_data.supplier_company_id
    responded_by_user_id: Union[int, float] = raw_data.responded_by_user_id
    unit_price: float = raw_data.unit_price
    currency: str = raw_data.currency
    lead_time_days: Union[int, float] = raw_data.lead_time_days
    payment_terms: str = raw_data.payment_terms
    sample_available: Union[int, float] = raw_data.sample_available
    notes: str = raw_data.notes
    ai_value_score: float = raw_data.ai_value_score
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "notes": notes,
        "rfq_id": rfq_id,
        "status": status,
        "currency": currency,
        "unit_price": unit_price,
        "created_at_dt": created_at_dt,
        "payment_terms": payment_terms,
        "updated_at_dt": updated_at_dt,
        "ai_value_score": ai_value_score,
        "lead_time_days": lead_time_days,
        "sample_available": sample_available,
        "supplier_company_id": supplier_company_id,
        "responded_by_user_id": responded_by_user_id,
    }
    new_rfq_responses = models.RfqResponses(**record_to_be_added)
    db.add(new_rfq_responses)
    db.commit()
    db.refresh(new_rfq_responses)
    rfq_responses_inserted_record = new_rfq_responses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_responses_inserted_record": rfq_responses_inserted_record},
    }
    return res


async def put_rfq_responses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRfqResponsesId,
):
    id: str = raw_data.id
    rfq_id: Union[int, float] = raw_data.rfq_id
    supplier_company_id: Union[int, float] = raw_data.supplier_company_id
    responded_by_user_id: Union[int, float] = raw_data.responded_by_user_id
    unit_price: float = raw_data.unit_price
    currency: str = raw_data.currency
    lead_time_days: Union[int, float] = raw_data.lead_time_days
    payment_terms: str = raw_data.payment_terms
    sample_available: Union[int, float] = raw_data.sample_available
    notes: str = raw_data.notes
    ai_value_score: float = raw_data.ai_value_score
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.RfqResponses)
    query = query.filter(and_(models.RfqResponses.id == id))
    rfq_responses_edited_record = query.first()

    if rfq_responses_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "rfq_id": rfq_id,
            "status": status,
            "currency": currency,
            "unit_price": unit_price,
            "created_at_dt": created_at_dt,
            "payment_terms": payment_terms,
            "updated_at_dt": updated_at_dt,
            "ai_value_score": ai_value_score,
            "lead_time_days": lead_time_days,
            "sample_available": sample_available,
            "supplier_company_id": supplier_company_id,
            "responded_by_user_id": responded_by_user_id,
        }.items():
            setattr(rfq_responses_edited_record, key, value)

        db.commit()

        db.refresh(rfq_responses_edited_record)

        rfq_responses_edited_record = (
            rfq_responses_edited_record.to_dict()
            if hasattr(rfq_responses_edited_record, "to_dict")
            else vars(rfq_responses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_responses_edited_record": rfq_responses_edited_record},
    }
    return res


async def delete_rfq_responses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RfqResponses)
    query = query.filter(and_(models.RfqResponses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rfq_responses_deleted = record_to_delete.to_dict()
    else:
        rfq_responses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_responses_deleted": rfq_responses_deleted},
    }
    return res


async def delete_companies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        companies_deleted = record_to_delete.to_dict()
    else:
        companies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_deleted": companies_deleted},
    }
    return res


async def put_company_certifications_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCompanyCertificationsId,
):
    id: str = raw_data.id
    company_id: Union[int, float] = raw_data.company_id
    certification_name: str = raw_data.certification_name
    issued_by: str = raw_data.issued_by
    issue_date: str = convert_to_datetime(raw_data.issue_date)
    expiry_date: str = convert_to_datetime(raw_data.expiry_date)
    document_url: str = raw_data.document_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CompanyCertifications)
    query = query.filter(and_(models.CompanyCertifications.id == id))
    company_certifications_edited_record = query.first()

    if company_certifications_edited_record:
        for key, value in {
            "id": id,
            "issued_by": issued_by,
            "company_id": company_id,
            "issue_date": issue_date,
            "expiry_date": expiry_date,
            "document_url": document_url,
            "created_at_dt": created_at_dt,
            "certification_name": certification_name,
        }.items():
            setattr(company_certifications_edited_record, key, value)

        db.commit()

        db.refresh(company_certifications_edited_record)

        company_certifications_edited_record = (
            company_certifications_edited_record.to_dict()
            if hasattr(company_certifications_edited_record, "to_dict")
            else vars(company_certifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "company_certifications_edited_record": company_certifications_edited_record
        },
    }
    return res


async def delete_company_certifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CompanyCertifications)
    query = query.filter(and_(models.CompanyCertifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        company_certifications_deleted = record_to_delete.to_dict()
    else:
        company_certifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_certifications_deleted": company_certifications_deleted},
    }
    return res


async def get_product_images_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))

    product_images_one = query.first()

    product_images_one = (
        (
            product_images_one.to_dict()
            if hasattr(product_images_one, "to_dict")
            else vars(product_images_one)
        )
        if product_images_one
        else product_images_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_one": product_images_one},
    }
    return res


async def get_rfq_ai_matches(
    request: Request,
    db: Session,
):

    query = db.query(models.RfqAiMatches)

    rfq_ai_matches_all = query.all()
    rfq_ai_matches_all = (
        [new_data.to_dict() for new_data in rfq_ai_matches_all]
        if rfq_ai_matches_all
        else rfq_ai_matches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_ai_matches_all": rfq_ai_matches_all},
    }
    return res


async def get_rfq_ai_matches_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RfqAiMatches)
    query = query.filter(and_(models.RfqAiMatches.id == id))

    rfq_ai_matches_one = query.first()

    rfq_ai_matches_one = (
        (
            rfq_ai_matches_one.to_dict()
            if hasattr(rfq_ai_matches_one, "to_dict")
            else vars(rfq_ai_matches_one)
        )
        if rfq_ai_matches_one
        else rfq_ai_matches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_ai_matches_one": rfq_ai_matches_one},
    }
    return res


async def post_rfq_ai_matches(
    request: Request,
    db: Session,
    raw_data: schemas.PostRfqAiMatches,
):
    rfq_id: Union[int, float] = raw_data.rfq_id
    matched_company_id: Union[int, float] = raw_data.matched_company_id
    ai_match_score: float = raw_data.ai_match_score
    match_reason: str = raw_data.match_reason
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "rfq_id": rfq_id,
        "match_reason": match_reason,
        "created_at_dt": created_at_dt,
        "ai_match_score": ai_match_score,
        "matched_company_id": matched_company_id,
    }
    new_rfq_ai_matches = models.RfqAiMatches(**record_to_be_added)
    db.add(new_rfq_ai_matches)
    db.commit()
    db.refresh(new_rfq_ai_matches)
    rfq_ai_matches_inserted_record = new_rfq_ai_matches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_ai_matches_inserted_record": rfq_ai_matches_inserted_record},
    }
    return res


async def put_rfq_ai_matches_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRfqAiMatchesId,
):
    id: str = raw_data.id
    rfq_id: Union[int, float] = raw_data.rfq_id
    matched_company_id: Union[int, float] = raw_data.matched_company_id
    ai_match_score: float = raw_data.ai_match_score
    match_reason: str = raw_data.match_reason
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RfqAiMatches)
    query = query.filter(and_(models.RfqAiMatches.id == id))
    rfq_ai_matches_edited_record = query.first()

    if rfq_ai_matches_edited_record:
        for key, value in {
            "id": id,
            "rfq_id": rfq_id,
            "match_reason": match_reason,
            "created_at_dt": created_at_dt,
            "ai_match_score": ai_match_score,
            "matched_company_id": matched_company_id,
        }.items():
            setattr(rfq_ai_matches_edited_record, key, value)

        db.commit()

        db.refresh(rfq_ai_matches_edited_record)

        rfq_ai_matches_edited_record = (
            rfq_ai_matches_edited_record.to_dict()
            if hasattr(rfq_ai_matches_edited_record, "to_dict")
            else vars(rfq_ai_matches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_ai_matches_edited_record": rfq_ai_matches_edited_record},
    }
    return res


async def delete_rfq_ai_matches_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RfqAiMatches)
    query = query.filter(and_(models.RfqAiMatches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rfq_ai_matches_deleted = record_to_delete.to_dict()
    else:
        rfq_ai_matches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rfq_ai_matches_deleted": rfq_ai_matches_deleted},
    }
    return res


async def post_product_images(
    request: Request,
    db: Session,
    raw_data: schemas.PostProductImages,
):
    product_id: Union[int, float] = raw_data.product_id
    image_url: str = raw_data.image_url
    sort_order: Union[int, float] = raw_data.sort_order
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "image_url": image_url,
        "product_id": product_id,
        "sort_order": sort_order,
        "created_at_dt": created_at_dt,
    }
    new_product_images = models.ProductImages(**record_to_be_added)
    db.add(new_product_images)
    db.commit()
    db.refresh(new_product_images)
    product_images_inserted_record = new_product_images.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_inserted_record": product_images_inserted_record},
    }
    return res


async def put_product_images_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductImagesId,
):
    id: str = raw_data.id
    product_id: Union[int, float] = raw_data.product_id
    image_url: str = raw_data.image_url
    sort_order: Union[int, float] = raw_data.sort_order
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))
    product_images_edited_record = query.first()

    if product_images_edited_record:
        for key, value in {
            "id": id,
            "image_url": image_url,
            "product_id": product_id,
            "sort_order": sort_order,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(product_images_edited_record, key, value)

        db.commit()

        db.refresh(product_images_edited_record)

        product_images_edited_record = (
            product_images_edited_record.to_dict()
            if hasattr(product_images_edited_record, "to_dict")
            else vars(product_images_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_edited_record": product_images_edited_record},
    }
    return res


async def delete_product_images_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_images_deleted = record_to_delete.to_dict()
    else:
        product_images_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_deleted": product_images_deleted},
    }
    return res


async def get_product_categories(
    request: Request,
    db: Session,
):

    query = db.query(models.ProductCategories)

    product_categories_all = query.all()
    product_categories_all = (
        [new_data.to_dict() for new_data in product_categories_all]
        if product_categories_all
        else product_categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_categories_all": product_categories_all},
    }
    return res


async def get_product_categories_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductCategories)
    query = query.filter(and_(models.ProductCategories.id == id))

    product_categories_one = query.first()

    product_categories_one = (
        (
            product_categories_one.to_dict()
            if hasattr(product_categories_one, "to_dict")
            else vars(product_categories_one)
        )
        if product_categories_one
        else product_categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_categories_one": product_categories_one},
    }
    return res


async def get_ai_match_queries(
    request: Request,
    db: Session,
):

    query = db.query(models.AiMatchQueries)

    ai_match_queries_all = query.all()
    ai_match_queries_all = (
        [new_data.to_dict() for new_data in ai_match_queries_all]
        if ai_match_queries_all
        else ai_match_queries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_queries_all": ai_match_queries_all},
    }
    return res


async def get_ai_match_queries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiMatchQueries)
    query = query.filter(and_(models.AiMatchQueries.id == id))

    ai_match_queries_one = query.first()

    ai_match_queries_one = (
        (
            ai_match_queries_one.to_dict()
            if hasattr(ai_match_queries_one, "to_dict")
            else vars(ai_match_queries_one)
        )
        if ai_match_queries_one
        else ai_match_queries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_queries_one": ai_match_queries_one},
    }
    return res


async def post_ai_match_queries(
    request: Request,
    db: Session,
    raw_data: schemas.PostAiMatchQueries,
):
    querying_user_id: Union[int, float] = raw_data.querying_user_id
    querying_company_id: Union[int, float] = raw_data.querying_company_id
    query_text: str = raw_data.query_text
    product_category: str = raw_data.product_category
    destination_country: str = raw_data.destination_country
    quantity: Union[int, float] = raw_data.quantity
    certifications_required: str = raw_data.certifications_required
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "quantity": quantity,
        "query_text": query_text,
        "created_at_dt": created_at_dt,
        "product_category": product_category,
        "querying_user_id": querying_user_id,
        "destination_country": destination_country,
        "querying_company_id": querying_company_id,
        "certifications_required": certifications_required,
    }
    new_ai_match_queries = models.AiMatchQueries(**record_to_be_added)
    db.add(new_ai_match_queries)
    db.commit()
    db.refresh(new_ai_match_queries)
    ai_match_queries_inserted_record = new_ai_match_queries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_queries_inserted_record": ai_match_queries_inserted_record},
    }
    return res


async def put_ai_match_queries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAiMatchQueriesId,
):
    id: str = raw_data.id
    querying_user_id: Union[int, float] = raw_data.querying_user_id
    querying_company_id: Union[int, float] = raw_data.querying_company_id
    query_text: str = raw_data.query_text
    product_category: str = raw_data.product_category
    destination_country: str = raw_data.destination_country
    quantity: Union[int, float] = raw_data.quantity
    certifications_required: str = raw_data.certifications_required
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AiMatchQueries)
    query = query.filter(and_(models.AiMatchQueries.id == id))
    ai_match_queries_edited_record = query.first()

    if ai_match_queries_edited_record:
        for key, value in {
            "id": id,
            "quantity": quantity,
            "query_text": query_text,
            "created_at_dt": created_at_dt,
            "product_category": product_category,
            "querying_user_id": querying_user_id,
            "destination_country": destination_country,
            "querying_company_id": querying_company_id,
            "certifications_required": certifications_required,
        }.items():
            setattr(ai_match_queries_edited_record, key, value)

        db.commit()

        db.refresh(ai_match_queries_edited_record)

        ai_match_queries_edited_record = (
            ai_match_queries_edited_record.to_dict()
            if hasattr(ai_match_queries_edited_record, "to_dict")
            else vars(ai_match_queries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_queries_edited_record": ai_match_queries_edited_record},
    }
    return res


async def get_analytics_events(
    request: Request,
    db: Session,
):

    query = db.query(models.AnalyticsEvents)

    analytics_events_all = query.all()
    analytics_events_all = (
        [new_data.to_dict() for new_data in analytics_events_all]
        if analytics_events_all
        else analytics_events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_all": analytics_events_all},
    }
    return res


async def post_product_categories(
    request: Request,
    db: Session,
    raw_data: schemas.PostProductCategories,
):
    parent_id: Union[int, float] = raw_data.parent_id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "parent_id": parent_id,
        "description": description,
        "created_at_dt": created_at_dt,
    }
    new_product_categories = models.ProductCategories(**record_to_be_added)
    db.add(new_product_categories)
    db.commit()
    db.refresh(new_product_categories)
    product_categories_inserted_record = new_product_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "product_categories_inserted_record": product_categories_inserted_record
        },
    }
    return res


async def put_product_categories_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductCategoriesId,
):
    id: str = raw_data.id
    parent_id: Union[int, float] = raw_data.parent_id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProductCategories)
    query = query.filter(and_(models.ProductCategories.id == id))
    product_categories_edited_record = query.first()

    if product_categories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "parent_id": parent_id,
            "description": description,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(product_categories_edited_record, key, value)

        db.commit()

        db.refresh(product_categories_edited_record)

        product_categories_edited_record = (
            product_categories_edited_record.to_dict()
            if hasattr(product_categories_edited_record, "to_dict")
            else vars(product_categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_categories_edited_record": product_categories_edited_record},
    }
    return res


async def delete_product_categories_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductCategories)
    query = query.filter(and_(models.ProductCategories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_categories_deleted = record_to_delete.to_dict()
    else:
        product_categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_categories_deleted": product_categories_deleted},
    }
    return res


async def delete_ai_match_queries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiMatchQueries)
    query = query.filter(and_(models.AiMatchQueries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_match_queries_deleted = record_to_delete.to_dict()
    else:
        ai_match_queries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_match_queries_deleted": ai_match_queries_deleted},
    }
    return res


async def get_analytics_events_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AnalyticsEvents)
    query = query.filter(and_(models.AnalyticsEvents.id == id))

    analytics_events_one = query.first()

    analytics_events_one = (
        (
            analytics_events_one.to_dict()
            if hasattr(analytics_events_one, "to_dict")
            else vars(analytics_events_one)
        )
        if analytics_events_one
        else analytics_events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_one": analytics_events_one},
    }
    return res


async def post_analytics_events(
    request: Request,
    db: Session,
    raw_data: schemas.PostAnalyticsEvents,
):
    user_id: Union[int, float] = raw_data.user_id
    company_id: Union[int, float] = raw_data.company_id
    event_type: str = raw_data.event_type
    entity_type: str = raw_data.entity_type
    entity_id: Union[int, float] = raw_data.entity_id
    metadata: str = raw_data.metadata
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "metadata": metadata,
        "entity_id": entity_id,
        "company_id": company_id,
        "event_type": event_type,
        "entity_type": entity_type,
        "created_at_dt": created_at_dt,
    }
    new_analytics_events = models.AnalyticsEvents(**record_to_be_added)
    db.add(new_analytics_events)
    db.commit()
    db.refresh(new_analytics_events)
    analytics_events_inserted_record = new_analytics_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_inserted_record": analytics_events_inserted_record},
    }
    return res


async def get_conversations(
    request: Request,
    db: Session,
):

    query = db.query(models.Conversations)

    conversations_all = query.all()
    conversations_all = (
        [new_data.to_dict() for new_data in conversations_all]
        if conversations_all
        else conversations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_all": conversations_all},
    }
    return res


async def get_conversations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Conversations)
    query = query.filter(and_(models.Conversations.id == id))

    conversations_one = query.first()

    conversations_one = (
        (
            conversations_one.to_dict()
            if hasattr(conversations_one, "to_dict")
            else vars(conversations_one)
        )
        if conversations_one
        else conversations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_one": conversations_one},
    }
    return res


async def get_behavioral_anomaly_flags(
    request: Request,
    db: Session,
):

    query = db.query(models.BehavioralAnomalyFlags)

    behavioral_anomaly_flags_all = query.all()
    behavioral_anomaly_flags_all = (
        [new_data.to_dict() for new_data in behavioral_anomaly_flags_all]
        if behavioral_anomaly_flags_all
        else behavioral_anomaly_flags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"behavioral_anomaly_flags_all": behavioral_anomaly_flags_all},
    }
    return res


async def put_analytics_events_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAnalyticsEventsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    company_id: Union[int, float] = raw_data.company_id
    event_type: str = raw_data.event_type
    entity_type: str = raw_data.entity_type
    entity_id: Union[int, float] = raw_data.entity_id
    metadata: str = raw_data.metadata
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AnalyticsEvents)
    query = query.filter(and_(models.AnalyticsEvents.id == id))
    analytics_events_edited_record = query.first()

    if analytics_events_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "metadata": metadata,
            "entity_id": entity_id,
            "company_id": company_id,
            "event_type": event_type,
            "entity_type": entity_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(analytics_events_edited_record, key, value)

        db.commit()

        db.refresh(analytics_events_edited_record)

        analytics_events_edited_record = (
            analytics_events_edited_record.to_dict()
            if hasattr(analytics_events_edited_record, "to_dict")
            else vars(analytics_events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_edited_record": analytics_events_edited_record},
    }
    return res


async def delete_analytics_events_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AnalyticsEvents)
    query = query.filter(and_(models.AnalyticsEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        analytics_events_deleted = record_to_delete.to_dict()
    else:
        analytics_events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_deleted": analytics_events_deleted},
    }
    return res


async def get_behavioral_anomaly_flags_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.BehavioralAnomalyFlags)
    query = query.filter(and_(models.BehavioralAnomalyFlags.id == id))

    behavioral_anomaly_flags_one = query.first()

    behavioral_anomaly_flags_one = (
        (
            behavioral_anomaly_flags_one.to_dict()
            if hasattr(behavioral_anomaly_flags_one, "to_dict")
            else vars(behavioral_anomaly_flags_one)
        )
        if behavioral_anomaly_flags_one
        else behavioral_anomaly_flags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"behavioral_anomaly_flags_one": behavioral_anomaly_flags_one},
    }
    return res


async def post_behavioral_anomaly_flags(
    request: Request,
    db: Session,
    raw_data: schemas.PostBehavioralAnomalyFlags,
):
    flagged_user_id: Union[int, float] = raw_data.flagged_user_id
    flagged_company_id: Union[int, float] = raw_data.flagged_company_id
    anomaly_type: str = raw_data.anomaly_type
    anomaly_detail: str = raw_data.anomaly_detail
    risk_score: float = raw_data.risk_score
    is_resolved: Union[int, float] = raw_data.is_resolved
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "risk_score": risk_score,
        "is_resolved": is_resolved,
        "anomaly_type": anomaly_type,
        "created_at_dt": created_at_dt,
        "anomaly_detail": anomaly_detail,
        "flagged_user_id": flagged_user_id,
        "flagged_company_id": flagged_company_id,
    }
    new_behavioral_anomaly_flags = models.BehavioralAnomalyFlags(**record_to_be_added)
    db.add(new_behavioral_anomaly_flags)
    db.commit()
    db.refresh(new_behavioral_anomaly_flags)
    behavioral_anomaly_flags_inserted_record = new_behavioral_anomaly_flags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "behavioral_anomaly_flags_inserted_record": behavioral_anomaly_flags_inserted_record
        },
    }
    return res


async def put_behavioral_anomaly_flags_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBehavioralAnomalyFlagsId,
):
    id: str = raw_data.id
    flagged_user_id: Union[int, float] = raw_data.flagged_user_id
    flagged_company_id: Union[int, float] = raw_data.flagged_company_id
    anomaly_type: str = raw_data.anomaly_type
    anomaly_detail: str = raw_data.anomaly_detail
    risk_score: float = raw_data.risk_score
    is_resolved: Union[int, float] = raw_data.is_resolved
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.BehavioralAnomalyFlags)
    query = query.filter(and_(models.BehavioralAnomalyFlags.id == id))
    behavioral_anomaly_flags_edited_record = query.first()

    if behavioral_anomaly_flags_edited_record:
        for key, value in {
            "id": id,
            "risk_score": risk_score,
            "is_resolved": is_resolved,
            "anomaly_type": anomaly_type,
            "created_at_dt": created_at_dt,
            "anomaly_detail": anomaly_detail,
            "flagged_user_id": flagged_user_id,
            "flagged_company_id": flagged_company_id,
        }.items():
            setattr(behavioral_anomaly_flags_edited_record, key, value)

        db.commit()

        db.refresh(behavioral_anomaly_flags_edited_record)

        behavioral_anomaly_flags_edited_record = (
            behavioral_anomaly_flags_edited_record.to_dict()
            if hasattr(behavioral_anomaly_flags_edited_record, "to_dict")
            else vars(behavioral_anomaly_flags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "behavioral_anomaly_flags_edited_record": behavioral_anomaly_flags_edited_record
        },
    }
    return res


async def delete_behavioral_anomaly_flags_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.BehavioralAnomalyFlags)
    query = query.filter(and_(models.BehavioralAnomalyFlags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        behavioral_anomaly_flags_deleted = record_to_delete.to_dict()
    else:
        behavioral_anomaly_flags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"behavioral_anomaly_flags_deleted": behavioral_anomaly_flags_deleted},
    }
    return res


async def post_conversations(
    request: Request,
    db: Session,
    raw_data: schemas.PostConversations,
):
    rfq_id: Union[int, float] = raw_data.rfq_id
    product_id: Union[int, float] = raw_data.product_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "rfq_id": rfq_id,
        "product_id": product_id,
        "created_at_dt": created_at_dt,
    }
    new_conversations = models.Conversations(**record_to_be_added)
    db.add(new_conversations)
    db.commit()
    db.refresh(new_conversations)
    conversations_inserted_record = new_conversations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_inserted_record": conversations_inserted_record},
    }
    return res


async def get_fraud_blacklist(
    request: Request,
    db: Session,
):

    query = db.query(models.FraudBlacklist)

    fraud_blacklist_all = query.all()
    fraud_blacklist_all = (
        [new_data.to_dict() for new_data in fraud_blacklist_all]
        if fraud_blacklist_all
        else fraud_blacklist_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_blacklist_all": fraud_blacklist_all},
    }
    return res


async def put_conversations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutConversationsId,
):
    id: str = raw_data.id
    rfq_id: Union[int, float] = raw_data.rfq_id
    product_id: Union[int, float] = raw_data.product_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Conversations)
    query = query.filter(and_(models.Conversations.id == id))
    conversations_edited_record = query.first()

    if conversations_edited_record:
        for key, value in {
            "id": id,
            "rfq_id": rfq_id,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(conversations_edited_record, key, value)

        db.commit()

        db.refresh(conversations_edited_record)

        conversations_edited_record = (
            conversations_edited_record.to_dict()
            if hasattr(conversations_edited_record, "to_dict")
            else vars(conversations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_edited_record": conversations_edited_record},
    }
    return res


async def delete_conversations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Conversations)
    query = query.filter(and_(models.Conversations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        conversations_deleted = record_to_delete.to_dict()
    else:
        conversations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"conversations_deleted": conversations_deleted},
    }
    return res


async def get_verification_submissions(
    request: Request,
    db: Session,
):

    query = db.query(models.VerificationSubmissions)

    verification_submissions_all = query.all()
    verification_submissions_all = (
        [new_data.to_dict() for new_data in verification_submissions_all]
        if verification_submissions_all
        else verification_submissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"verification_submissions_all": verification_submissions_all},
    }
    return res


async def get_fraud_blacklist_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FraudBlacklist)
    query = query.filter(and_(models.FraudBlacklist.id == id))

    fraud_blacklist_one = query.first()

    fraud_blacklist_one = (
        (
            fraud_blacklist_one.to_dict()
            if hasattr(fraud_blacklist_one, "to_dict")
            else vars(fraud_blacklist_one)
        )
        if fraud_blacklist_one
        else fraud_blacklist_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_blacklist_one": fraud_blacklist_one},
    }
    return res


async def post_fraud_blacklist(
    request: Request,
    db: Session,
    raw_data: schemas.PostFraudBlacklist,
):
    entity_type: str = raw_data.entity_type
    entity_value: str = raw_data.entity_value
    reason: str = raw_data.reason
    added_by_user_id: Union[int, float] = raw_data.added_by_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "reason": reason,
        "entity_type": entity_type,
        "entity_value": entity_value,
        "created_at_dt": created_at_dt,
        "added_by_user_id": added_by_user_id,
    }
    new_fraud_blacklist = models.FraudBlacklist(**record_to_be_added)
    db.add(new_fraud_blacklist)
    db.commit()
    db.refresh(new_fraud_blacklist)
    fraud_blacklist_inserted_record = new_fraud_blacklist.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_blacklist_inserted_record": fraud_blacklist_inserted_record},
    }
    return res


async def put_fraud_blacklist_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFraudBlacklistId,
):
    id: str = raw_data.id
    entity_type: str = raw_data.entity_type
    entity_value: str = raw_data.entity_value
    reason: str = raw_data.reason
    added_by_user_id: Union[int, float] = raw_data.added_by_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.FraudBlacklist)
    query = query.filter(and_(models.FraudBlacklist.id == id))
    fraud_blacklist_edited_record = query.first()

    if fraud_blacklist_edited_record:
        for key, value in {
            "id": id,
            "reason": reason,
            "entity_type": entity_type,
            "entity_value": entity_value,
            "created_at_dt": created_at_dt,
            "added_by_user_id": added_by_user_id,
        }.items():
            setattr(fraud_blacklist_edited_record, key, value)

        db.commit()

        db.refresh(fraud_blacklist_edited_record)

        fraud_blacklist_edited_record = (
            fraud_blacklist_edited_record.to_dict()
            if hasattr(fraud_blacklist_edited_record, "to_dict")
            else vars(fraud_blacklist_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_blacklist_edited_record": fraud_blacklist_edited_record},
    }
    return res


async def delete_fraud_blacklist_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FraudBlacklist)
    query = query.filter(and_(models.FraudBlacklist.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        fraud_blacklist_deleted = record_to_delete.to_dict()
    else:
        fraud_blacklist_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fraud_blacklist_deleted": fraud_blacklist_deleted},
    }
    return res


async def get_verification_submissions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.VerificationSubmissions)
    query = query.filter(and_(models.VerificationSubmissions.id == id))

    verification_submissions_one = query.first()

    verification_submissions_one = (
        (
            verification_submissions_one.to_dict()
            if hasattr(verification_submissions_one, "to_dict")
            else vars(verification_submissions_one)
        )
        if verification_submissions_one
        else verification_submissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"verification_submissions_one": verification_submissions_one},
    }
    return res


async def post_verification_submissions(
    request: Request,
    db: Session,
    raw_data: schemas.PostVerificationSubmissions,
):
    company_id: Union[int, float] = raw_data.company_id
    submitted_by_user_id: Union[int, float] = raw_data.submitted_by_user_id
    reviewed_by_user_id: Union[int, float] = raw_data.reviewed_by_user_id
    business_registration_url: str = raw_data.business_registration_url
    tax_certificate_url: str = raw_data.tax_certificate_url
    trade_license_url: str = raw_data.trade_license_url
    bank_reference_url: str = raw_data.bank_reference_url
    ai_prescreening_notes: str = raw_data.ai_prescreening_notes
    review_notes: str = raw_data.review_notes
    status: str = raw_data.status
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)
    reviewed_at_dt: str = convert_to_datetime(raw_data.reviewed_at_dt)

    record_to_be_added = {
        "status": status,
        "company_id": company_id,
        "review_notes": review_notes,
        "reviewed_at_dt": reviewed_at_dt,
        "submitted_at_dt": submitted_at_dt,
        "trade_license_url": trade_license_url,
        "bank_reference_url": bank_reference_url,
        "reviewed_by_user_id": reviewed_by_user_id,
        "tax_certificate_url": tax_certificate_url,
        "submitted_by_user_id": submitted_by_user_id,
        "ai_prescreening_notes": ai_prescreening_notes,
        "business_registration_url": business_registration_url,
    }
    new_verification_submissions = models.VerificationSubmissions(**record_to_be_added)
    db.add(new_verification_submissions)
    db.commit()
    db.refresh(new_verification_submissions)
    verification_submissions_inserted_record = new_verification_submissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "verification_submissions_inserted_record": verification_submissions_inserted_record
        },
    }
    return res


async def put_verification_submissions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutVerificationSubmissionsId,
):
    id: str = raw_data.id
    company_id: Union[int, float] = raw_data.company_id
    submitted_by_user_id: Union[int, float] = raw_data.submitted_by_user_id
    reviewed_by_user_id: Union[int, float] = raw_data.reviewed_by_user_id
    business_registration_url: str = raw_data.business_registration_url
    tax_certificate_url: str = raw_data.tax_certificate_url
    trade_license_url: str = raw_data.trade_license_url
    bank_reference_url: str = raw_data.bank_reference_url
    ai_prescreening_notes: str = raw_data.ai_prescreening_notes
    review_notes: str = raw_data.review_notes
    status: str = raw_data.status
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)
    reviewed_at_dt: str = convert_to_datetime(raw_data.reviewed_at_dt)

    query = db.query(models.VerificationSubmissions)
    query = query.filter(and_(models.VerificationSubmissions.id == id))
    verification_submissions_edited_record = query.first()

    if verification_submissions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "company_id": company_id,
            "review_notes": review_notes,
            "reviewed_at_dt": reviewed_at_dt,
            "submitted_at_dt": submitted_at_dt,
            "trade_license_url": trade_license_url,
            "bank_reference_url": bank_reference_url,
            "reviewed_by_user_id": reviewed_by_user_id,
            "tax_certificate_url": tax_certificate_url,
            "submitted_by_user_id": submitted_by_user_id,
            "ai_prescreening_notes": ai_prescreening_notes,
            "business_registration_url": business_registration_url,
        }.items():
            setattr(verification_submissions_edited_record, key, value)

        db.commit()

        db.refresh(verification_submissions_edited_record)

        verification_submissions_edited_record = (
            verification_submissions_edited_record.to_dict()
            if hasattr(verification_submissions_edited_record, "to_dict")
            else vars(verification_submissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "verification_submissions_edited_record": verification_submissions_edited_record
        },
    }
    return res


async def delete_verification_submissions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.VerificationSubmissions)
    query = query.filter(and_(models.VerificationSubmissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        verification_submissions_deleted = record_to_delete.to_dict()
    else:
        verification_submissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"verification_submissions_deleted": verification_submissions_deleted},
    }
    return res


async def get_system_announcements(
    request: Request,
    db: Session,
):

    query = db.query(models.SystemAnnouncements)

    system_announcements_all = query.all()
    system_announcements_all = (
        [new_data.to_dict() for new_data in system_announcements_all]
        if system_announcements_all
        else system_announcements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_announcements_all": system_announcements_all},
    }
    return res


async def get_system_announcements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SystemAnnouncements)
    query = query.filter(and_(models.SystemAnnouncements.id == id))

    system_announcements_one = query.first()

    system_announcements_one = (
        (
            system_announcements_one.to_dict()
            if hasattr(system_announcements_one, "to_dict")
            else vars(system_announcements_one)
        )
        if system_announcements_one
        else system_announcements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_announcements_one": system_announcements_one},
    }
    return res


async def post_system_announcements(
    request: Request,
    db: Session,
    raw_data: schemas.PostSystemAnnouncements,
):
    created_by_user_id: Union[int, float] = raw_data.created_by_user_id
    title: str = raw_data.title
    body: str = raw_data.body
    target_role: str = raw_data.target_role
    is_active: Union[int, float] = raw_data.is_active
    published_at_dt: str = convert_to_datetime(raw_data.published_at_dt)
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "body": body,
        "title": title,
        "is_active": is_active,
        "target_role": target_role,
        "created_at_dt": created_at_dt,
        "expires_at_dt": expires_at_dt,
        "published_at_dt": published_at_dt,
        "created_by_user_id": created_by_user_id,
    }
    new_system_announcements = models.SystemAnnouncements(**record_to_be_added)
    db.add(new_system_announcements)
    db.commit()
    db.refresh(new_system_announcements)
    system_announcements_inserted_record = new_system_announcements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "system_announcements_inserted_record": system_announcements_inserted_record
        },
    }
    return res


async def put_system_announcements_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSystemAnnouncementsId,
):
    id: str = raw_data.id
    created_by_user_id: Union[int, float] = raw_data.created_by_user_id
    title: str = raw_data.title
    body: str = raw_data.body
    target_role: str = raw_data.target_role
    is_active: Union[int, float] = raw_data.is_active
    published_at_dt: str = convert_to_datetime(raw_data.published_at_dt)
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SystemAnnouncements)
    query = query.filter(and_(models.SystemAnnouncements.id == id))
    system_announcements_edited_record = query.first()

    if system_announcements_edited_record:
        for key, value in {
            "id": id,
            "body": body,
            "title": title,
            "is_active": is_active,
            "target_role": target_role,
            "created_at_dt": created_at_dt,
            "expires_at_dt": expires_at_dt,
            "published_at_dt": published_at_dt,
            "created_by_user_id": created_by_user_id,
        }.items():
            setattr(system_announcements_edited_record, key, value)

        db.commit()

        db.refresh(system_announcements_edited_record)

        system_announcements_edited_record = (
            system_announcements_edited_record.to_dict()
            if hasattr(system_announcements_edited_record, "to_dict")
            else vars(system_announcements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "system_announcements_edited_record": system_announcements_edited_record
        },
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_system_announcements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SystemAnnouncements)
    query = query.filter(and_(models.SystemAnnouncements.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        system_announcements_deleted = record_to_delete.to_dict()
    else:
        system_announcements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_announcements_deleted": system_announcements_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
