from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AiMatchQueries(BaseModel):
    querying_user_id: int
    querying_company_id: Optional[Union[int, float]]=None
    query_text: str
    product_category: Optional[str]=None
    destination_country: Optional[str]=None
    quantity: Optional[Union[int, float]]=None
    certifications_required: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAiMatchQueries(BaseModel):
    querying_user_id: int
    querying_company_id: Optional[Union[int, float]]=None
    query_text: str
    product_category: Optional[str]=None
    destination_country: Optional[str]=None
    quantity: Optional[Union[int, float]]=None
    certifications_required: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AiMatchResults(BaseModel):
    query_id: int
    matched_company_id: int
    match_score: float
    match_rank: int
    match_reason: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAiMatchResults(BaseModel):
    query_id: int
    matched_company_id: int
    match_score: float
    match_rank: int
    match_reason: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AnalyticsEvents(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_id: Optional[Union[int, float]]=None
    event_type: str
    entity_type: Optional[str]=None
    entity_id: Optional[Union[int, float]]=None
    metadata: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAnalyticsEvents(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_id: Optional[Union[int, float]]=None
    event_type: str
    entity_type: Optional[str]=None
    entity_id: Optional[Union[int, float]]=None
    metadata: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class BehavioralAnomalyFlags(BaseModel):
    flagged_user_id: int
    flagged_company_id: Optional[Union[int, float]]=None
    anomaly_type: str
    anomaly_detail: Optional[str]=None
    risk_score: Optional[float]=None
    is_resolved: int
    created_at_dt: Optional[Any]=None


class ReadBehavioralAnomalyFlags(BaseModel):
    flagged_user_id: int
    flagged_company_id: Optional[Union[int, float]]=None
    anomaly_type: str
    anomaly_detail: Optional[str]=None
    risk_score: Optional[float]=None
    is_resolved: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    user_id: int
    legal_name: str
    trade_name: Optional[str]=None
    country: str
    industry_category: Optional[str]=None
    verification_status: str
    trust_score: int
    description: Optional[str]=None
    website: Optional[str]=None
    founded_year: Optional[Union[int, float]]=None
    employee_count: Optional[str]=None
    annual_revenue_range: Optional[str]=None
    logo_url: Optional[str]=None
    banner_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCompanies(BaseModel):
    user_id: int
    legal_name: str
    trade_name: Optional[str]=None
    country: str
    industry_category: Optional[str]=None
    verification_status: str
    trust_score: int
    description: Optional[str]=None
    website: Optional[str]=None
    founded_year: Optional[Union[int, float]]=None
    employee_count: Optional[str]=None
    annual_revenue_range: Optional[str]=None
    logo_url: Optional[str]=None
    banner_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CompanyCertifications(BaseModel):
    company_id: int
    certification_name: str
    issued_by: Optional[str]=None
    issue_date: Optional[str]=None
    expiry_date: Optional[str]=None
    document_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCompanyCertifications(BaseModel):
    company_id: int
    certification_name: str
    issued_by: Optional[str]=None
    issue_date: Optional[str]=None
    expiry_date: Optional[str]=None
    document_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ConversationParticipants(BaseModel):
    conversation_id: int
    user_id: int
    joined_at_dt: Optional[Any]=None


class ReadConversationParticipants(BaseModel):
    conversation_id: int
    user_id: int
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Conversations(BaseModel):
    rfq_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadConversations(BaseModel):
    rfq_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FraudBlacklist(BaseModel):
    entity_type: str
    entity_value: str
    reason: Optional[str]=None
    added_by_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadFraudBlacklist(BaseModel):
    entity_type: str
    entity_value: str
    reason: Optional[str]=None
    added_by_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FraudReports(BaseModel):
    reported_by_user_id: int
    reported_company_id: Optional[Union[int, float]]=None
    reported_user_id: Optional[Union[int, float]]=None
    report_reason: str
    description: Optional[str]=None
    evidence_url: Optional[str]=None
    status: str
    reviewed_by_user_id: Optional[Union[int, float]]=None
    reviewed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadFraudReports(BaseModel):
    reported_by_user_id: int
    reported_company_id: Optional[Union[int, float]]=None
    reported_user_id: Optional[Union[int, float]]=None
    report_reason: str
    description: Optional[str]=None
    evidence_url: Optional[str]=None
    status: str
    reviewed_by_user_id: Optional[Union[int, float]]=None
    reviewed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MarketDemandSignals(BaseModel):
    product_category: str
    region: str
    signal_date: str
    demand_index: Optional[float]=None
    rfq_volume: Optional[Union[int, float]]=None
    avg_target_price: Optional[float]=None
    currency: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMarketDemandSignals(BaseModel):
    product_category: str
    region: str
    signal_date: str
    demand_index: Optional[float]=None
    rfq_volume: Optional[Union[int, float]]=None
    avg_target_price: Optional[float]=None
    currency: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    conversation_id: int
    sender_user_id: int
    receiver_user_id: Optional[Union[int, float]]=None
    rfq_id: Optional[Union[int, float]]=None
    content: str
    original_language: Optional[str]=None
    translated_content: Optional[str]=None
    is_ai_suggested: int
    is_read: int
    attachment_url: Optional[str]=None
    attachment_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    conversation_id: int
    sender_user_id: int
    receiver_user_id: Optional[Union[int, float]]=None
    rfq_id: Optional[Union[int, float]]=None
    content: str
    original_language: Optional[str]=None
    translated_content: Optional[str]=None
    is_ai_suggested: int
    is_read: int
    attachment_url: Optional[str]=None
    attachment_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductAiTags(BaseModel):
    product_id: int
    tag: str
    created_at_dt: Optional[Any]=None


class ReadProductAiTags(BaseModel):
    product_id: int
    tag: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductCategories(BaseModel):
    parent_id: Optional[Union[int, float]]=None
    name: str
    slug: str
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProductCategories(BaseModel):
    parent_id: Optional[Union[int, float]]=None
    name: str
    slug: str
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductCertifications(BaseModel):
    product_id: int
    certification_name: str
    created_at_dt: Optional[Any]=None


class ReadProductCertifications(BaseModel):
    product_id: int
    certification_name: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductImages(BaseModel):
    product_id: int
    image_url: str
    sort_order: int
    created_at_dt: Optional[Any]=None


class ReadProductImages(BaseModel):
    product_id: int
    image_url: str
    sort_order: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    company_id: int
    name: str
    description: Optional[str]=None
    hs_code: Optional[str]=None
    category: str
    subcategory: Optional[str]=None
    moq: int
    price_min: Optional[float]=None
    price_max: Optional[float]=None
    currency: Optional[str]=None
    lead_time_days: Optional[Union[int, float]]=None
    status: str
    ai_generated_description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    company_id: int
    name: str
    description: Optional[str]=None
    hs_code: Optional[str]=None
    category: str
    subcategory: Optional[str]=None
    moq: int
    price_min: Optional[float]=None
    price_max: Optional[float]=None
    currency: Optional[str]=None
    lead_time_days: Optional[Union[int, float]]=None
    status: str
    ai_generated_description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RfqAiMatches(BaseModel):
    rfq_id: int
    matched_company_id: int
    ai_match_score: Optional[float]=None
    match_reason: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRfqAiMatches(BaseModel):
    rfq_id: int
    matched_company_id: int
    ai_match_score: Optional[float]=None
    match_reason: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RfqResponses(BaseModel):
    rfq_id: int
    supplier_company_id: int
    responded_by_user_id: int
    unit_price: Optional[float]=None
    currency: Optional[str]=None
    lead_time_days: Optional[Union[int, float]]=None
    payment_terms: Optional[str]=None
    sample_available: Optional[Union[int, float]]=None
    notes: Optional[str]=None
    ai_value_score: Optional[float]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadRfqResponses(BaseModel):
    rfq_id: int
    supplier_company_id: int
    responded_by_user_id: int
    unit_price: Optional[float]=None
    currency: Optional[str]=None
    lead_time_days: Optional[Union[int, float]]=None
    payment_terms: Optional[str]=None
    sample_available: Optional[Union[int, float]]=None
    notes: Optional[str]=None
    ai_value_score: Optional[float]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Rfqs(BaseModel):
    requester_company_id: int
    created_by_user_id: int
    product_name: str
    description: Optional[str]=None
    quantity: int
    target_price: Optional[float]=None
    currency: Optional[str]=None
    incoterm: Optional[str]=None
    destination_country: Optional[str]=None
    urgency_level: str
    status: str
    deadline_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadRfqs(BaseModel):
    requester_company_id: int
    created_by_user_id: int
    product_name: str
    description: Optional[str]=None
    quantity: int
    target_price: Optional[float]=None
    currency: Optional[str]=None
    incoterm: Optional[str]=None
    destination_country: Optional[str]=None
    urgency_level: str
    status: str
    deadline_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SupportedLanguages(BaseModel):
    language_code: str
    language_name: str
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadSupportedLanguages(BaseModel):
    language_code: str
    language_name: str
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SystemAnnouncements(BaseModel):
    created_by_user_id: int
    title: str
    body: str
    target_role: Optional[str]=None
    is_active: int
    published_at_dt: Optional[Any]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadSystemAnnouncements(BaseModel):
    created_by_user_id: int
    title: str
    body: str
    target_role: Optional[str]=None
    is_active: int
    published_at_dt: Optional[Any]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class VerificationSubmissions(BaseModel):
    company_id: int
    submitted_by_user_id: int
    reviewed_by_user_id: Optional[Union[int, float]]=None
    business_registration_url: Optional[str]=None
    tax_certificate_url: Optional[str]=None
    trade_license_url: Optional[str]=None
    bank_reference_url: Optional[str]=None
    ai_prescreening_notes: Optional[str]=None
    review_notes: Optional[str]=None
    status: str
    submitted_at_dt: Optional[Any]=None
    reviewed_at_dt: Optional[Any]=None


class ReadVerificationSubmissions(BaseModel):
    company_id: int
    submitted_by_user_id: int
    reviewed_by_user_id: Optional[Union[int, float]]=None
    business_registration_url: Optional[str]=None
    tax_certificate_url: Optional[str]=None
    trade_license_url: Optional[str]=None
    bank_reference_url: Optional[str]=None
    ai_prescreening_notes: Optional[str]=None
    review_notes: Optional[str]=None
    status: str
    submitted_at_dt: Optional[Any]=None
    reviewed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    company_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    hs_code: Optional[str]=None
    category: str = Field(..., max_length=100)
    subcategory: Optional[str]=None
    moq: Union[int, float] = Field(...)
    price_min: Optional[Any]=None
    price_max: Optional[Any]=None
    currency: Optional[str]=None
    lead_time_days: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=20)
    ai_generated_description: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiMatchResults(BaseModel):
    query_id: Union[int, float] = Field(...)
    matched_company_id: Union[int, float] = Field(...)
    match_score: Any = Field(...)
    match_rank: Union[int, float] = Field(...)
    match_reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiMatchResultsId(BaseModel):
    id: str = Field(..., max_length=100)
    query_id: Union[int, float] = Field(...)
    matched_company_id: Union[int, float] = Field(...)
    match_score: Any = Field(...)
    match_rank: Union[int, float] = Field(...)
    match_reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFraudReports(BaseModel):
    reported_by_user_id: Union[int, float] = Field(...)
    reported_company_id: Optional[Union[int, float]]=None
    reported_user_id: Optional[Union[int, float]]=None
    report_reason: str = Field(..., max_length=255)
    description: Optional[str]=None
    evidence_url: Optional[str]=None
    status: str = Field(..., max_length=20)
    reviewed_by_user_id: Optional[Union[int, float]]=None
    reviewed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFraudReportsId(BaseModel):
    id: str = Field(..., max_length=100)
    reported_by_user_id: Union[int, float] = Field(...)
    reported_company_id: Optional[Union[int, float]]=None
    reported_user_id: Optional[Union[int, float]]=None
    report_reason: str = Field(..., max_length=255)
    description: Optional[str]=None
    evidence_url: Optional[str]=None
    status: str = Field(..., max_length=20)
    reviewed_by_user_id: Optional[Union[int, float]]=None
    reviewed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductCertifications(BaseModel):
    product_id: Union[int, float] = Field(...)
    certification_name: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductCertificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    certification_name: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductAiTags(BaseModel):
    product_id: Union[int, float] = Field(...)
    tag: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductAiTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    tag: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSupportedLanguages(BaseModel):
    language_code: str = Field(..., max_length=10)
    language_name: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    company_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    hs_code: Optional[str]=None
    category: str = Field(..., max_length=100)
    subcategory: Optional[str]=None
    moq: Union[int, float] = Field(...)
    price_min: Optional[Any]=None
    price_max: Optional[Any]=None
    currency: Optional[str]=None
    lead_time_days: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=20)
    ai_generated_description: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    conversation_id: Union[int, float] = Field(...)
    sender_user_id: Union[int, float] = Field(...)
    receiver_user_id: Optional[Union[int, float]]=None
    rfq_id: Optional[Union[int, float]]=None
    content: str = Field(..., max_length=100)
    original_language: Optional[str]=None
    translated_content: Optional[str]=None
    is_ai_suggested: Union[int, float] = Field(...)
    is_read: Union[int, float] = Field(...)
    attachment_url: Optional[str]=None
    attachment_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    conversation_id: Union[int, float] = Field(...)
    sender_user_id: Union[int, float] = Field(...)
    receiver_user_id: Optional[Union[int, float]]=None
    rfq_id: Optional[Union[int, float]]=None
    content: str = Field(..., max_length=100)
    original_language: Optional[str]=None
    translated_content: Optional[str]=None
    is_ai_suggested: Union[int, float] = Field(...)
    is_read: Union[int, float] = Field(...)
    attachment_url: Optional[str]=None
    attachment_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostConversationParticipants(BaseModel):
    conversation_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConversationParticipantsId(BaseModel):
    id: str = Field(..., max_length=100)
    conversation_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSupportedLanguagesId(BaseModel):
    id: str = Field(..., max_length=100)
    language_code: str = Field(..., max_length=10)
    language_name: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMarketDemandSignals(BaseModel):
    product_category: str = Field(..., max_length=100)
    region: str = Field(..., max_length=100)
    signal_date: str = Field(..., max_length=100)
    demand_index: Optional[Any]=None
    rfq_volume: Optional[Union[int, float]]=None
    avg_target_price: Optional[Any]=None
    currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMarketDemandSignalsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_category: str = Field(..., max_length=100)
    region: str = Field(..., max_length=100)
    signal_date: str = Field(..., max_length=100)
    demand_index: Optional[Any]=None
    rfq_volume: Optional[Union[int, float]]=None
    avg_target_price: Optional[Any]=None
    currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRfqs(BaseModel):
    requester_company_id: Union[int, float] = Field(...)
    created_by_user_id: Union[int, float] = Field(...)
    product_name: str = Field(..., max_length=255)
    description: Optional[str]=None
    quantity: Union[int, float] = Field(...)
    target_price: Optional[Any]=None
    currency: Optional[str]=None
    incoterm: Optional[str]=None
    destination_country: Optional[str]=None
    urgency_level: str = Field(..., max_length=20)
    status: str = Field(..., max_length=30)
    deadline_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRfqsId(BaseModel):
    id: str = Field(..., max_length=100)
    requester_company_id: Union[int, float] = Field(...)
    created_by_user_id: Union[int, float] = Field(...)
    product_name: str = Field(..., max_length=255)
    description: Optional[str]=None
    quantity: Union[int, float] = Field(...)
    target_price: Optional[Any]=None
    currency: Optional[str]=None
    incoterm: Optional[str]=None
    destination_country: Optional[str]=None
    urgency_level: str = Field(..., max_length=20)
    status: str = Field(..., max_length=30)
    deadline_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompanyCertifications(BaseModel):
    company_id: Union[int, float] = Field(...)
    certification_name: str = Field(..., max_length=100)
    issued_by: Optional[str]=None
    issue_date: Optional[str]=None
    expiry_date: Optional[str]=None
    document_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    user_id: Union[int, float] = Field(...)
    legal_name: str = Field(..., max_length=255)
    trade_name: Optional[str]=None
    country: str = Field(..., max_length=100)
    industry_category: Optional[str]=None
    verification_status: str = Field(..., max_length=20)
    trust_score: Union[int, float] = Field(...)
    description: Optional[str]=None
    website: Optional[str]=None
    founded_year: Optional[Union[int, float]]=None
    employee_count: Optional[str]=None
    annual_revenue_range: Optional[str]=None
    logo_url: Optional[str]=None
    banner_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    legal_name: str = Field(..., max_length=255)
    trade_name: Optional[str]=None
    country: str = Field(..., max_length=100)
    industry_category: Optional[str]=None
    verification_status: str = Field(..., max_length=20)
    trust_score: Union[int, float] = Field(...)
    description: Optional[str]=None
    website: Optional[str]=None
    founded_year: Optional[Union[int, float]]=None
    employee_count: Optional[str]=None
    annual_revenue_range: Optional[str]=None
    logo_url: Optional[str]=None
    banner_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRfqResponses(BaseModel):
    rfq_id: Union[int, float] = Field(...)
    supplier_company_id: Union[int, float] = Field(...)
    responded_by_user_id: Union[int, float] = Field(...)
    unit_price: Optional[Any]=None
    currency: Optional[str]=None
    lead_time_days: Optional[Union[int, float]]=None
    payment_terms: Optional[str]=None
    sample_available: Optional[Union[int, float]]=None
    notes: Optional[str]=None
    ai_value_score: Optional[Any]=None
    status: str = Field(..., max_length=30)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRfqResponsesId(BaseModel):
    id: str = Field(..., max_length=100)
    rfq_id: Union[int, float] = Field(...)
    supplier_company_id: Union[int, float] = Field(...)
    responded_by_user_id: Union[int, float] = Field(...)
    unit_price: Optional[Any]=None
    currency: Optional[str]=None
    lead_time_days: Optional[Union[int, float]]=None
    payment_terms: Optional[str]=None
    sample_available: Optional[Union[int, float]]=None
    notes: Optional[str]=None
    ai_value_score: Optional[Any]=None
    status: str = Field(..., max_length=30)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompanyCertificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    company_id: Union[int, float] = Field(...)
    certification_name: str = Field(..., max_length=100)
    issued_by: Optional[str]=None
    issue_date: Optional[str]=None
    expiry_date: Optional[str]=None
    document_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRfqAiMatches(BaseModel):
    rfq_id: Union[int, float] = Field(...)
    matched_company_id: Union[int, float] = Field(...)
    ai_match_score: Optional[Any]=None
    match_reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRfqAiMatchesId(BaseModel):
    id: str = Field(..., max_length=100)
    rfq_id: Union[int, float] = Field(...)
    matched_company_id: Union[int, float] = Field(...)
    ai_match_score: Optional[Any]=None
    match_reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductImages(BaseModel):
    product_id: Union[int, float] = Field(...)
    image_url: str = Field(..., max_length=500)
    sort_order: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductImagesId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    image_url: str = Field(..., max_length=500)
    sort_order: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiMatchQueries(BaseModel):
    querying_user_id: Union[int, float] = Field(...)
    querying_company_id: Optional[Union[int, float]]=None
    query_text: str = Field(..., max_length=100)
    product_category: Optional[str]=None
    destination_country: Optional[str]=None
    quantity: Optional[Union[int, float]]=None
    certifications_required: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiMatchQueriesId(BaseModel):
    id: str = Field(..., max_length=100)
    querying_user_id: Union[int, float] = Field(...)
    querying_company_id: Optional[Union[int, float]]=None
    query_text: str = Field(..., max_length=100)
    product_category: Optional[str]=None
    destination_country: Optional[str]=None
    quantity: Optional[Union[int, float]]=None
    certifications_required: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductCategories(BaseModel):
    parent_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    parent_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAnalyticsEvents(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_id: Optional[Union[int, float]]=None
    event_type: str = Field(..., max_length=100)
    entity_type: Optional[str]=None
    entity_id: Optional[Union[int, float]]=None
    metadata: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAnalyticsEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    company_id: Optional[Union[int, float]]=None
    event_type: str = Field(..., max_length=100)
    entity_type: Optional[str]=None
    entity_id: Optional[Union[int, float]]=None
    metadata: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBehavioralAnomalyFlags(BaseModel):
    flagged_user_id: Union[int, float] = Field(...)
    flagged_company_id: Optional[Union[int, float]]=None
    anomaly_type: str = Field(..., max_length=100)
    anomaly_detail: Optional[str]=None
    risk_score: Optional[Any]=None
    is_resolved: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBehavioralAnomalyFlagsId(BaseModel):
    id: str = Field(..., max_length=100)
    flagged_user_id: Union[int, float] = Field(...)
    flagged_company_id: Optional[Union[int, float]]=None
    anomaly_type: str = Field(..., max_length=100)
    anomaly_detail: Optional[str]=None
    risk_score: Optional[Any]=None
    is_resolved: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostConversations(BaseModel):
    rfq_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConversationsId(BaseModel):
    id: str = Field(..., max_length=100)
    rfq_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFraudBlacklist(BaseModel):
    entity_type: str = Field(..., max_length=20)
    entity_value: str = Field(..., max_length=255)
    reason: Optional[str]=None
    added_by_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFraudBlacklistId(BaseModel):
    id: str = Field(..., max_length=100)
    entity_type: str = Field(..., max_length=20)
    entity_value: str = Field(..., max_length=255)
    reason: Optional[str]=None
    added_by_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVerificationSubmissions(BaseModel):
    company_id: Union[int, float] = Field(...)
    submitted_by_user_id: Union[int, float] = Field(...)
    reviewed_by_user_id: Optional[Union[int, float]]=None
    business_registration_url: Optional[str]=None
    tax_certificate_url: Optional[str]=None
    trade_license_url: Optional[str]=None
    bank_reference_url: Optional[str]=None
    ai_prescreening_notes: Optional[str]=None
    review_notes: Optional[str]=None
    status: str = Field(..., max_length=20)
    submitted_at_dt: Optional[str]=None
    reviewed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVerificationSubmissionsId(BaseModel):
    id: str = Field(..., max_length=100)
    company_id: Union[int, float] = Field(...)
    submitted_by_user_id: Union[int, float] = Field(...)
    reviewed_by_user_id: Optional[Union[int, float]]=None
    business_registration_url: Optional[str]=None
    tax_certificate_url: Optional[str]=None
    trade_license_url: Optional[str]=None
    bank_reference_url: Optional[str]=None
    ai_prescreening_notes: Optional[str]=None
    review_notes: Optional[str]=None
    status: str = Field(..., max_length=20)
    submitted_at_dt: Optional[str]=None
    reviewed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSystemAnnouncements(BaseModel):
    created_by_user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    body: str = Field(..., max_length=100)
    target_role: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    published_at_dt: Optional[str]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSystemAnnouncementsId(BaseModel):
    id: str = Field(..., max_length=100)
    created_by_user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    body: str = Field(..., max_length=100)
    target_role: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    published_at_dt: Optional[str]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAiMatchResultsIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_match_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiMatchResultsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_match_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFraudReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_fraud_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFraudReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_fraud_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductCertificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_product_certifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductCertificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_certifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductAiTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_product_ai_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductAiTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_ai_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSupportedLanguagesIdQueryParams(BaseModel):
    """Query parameter validation for get_supported_languages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetConversationParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for get_conversation_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRfqResponsesIdQueryParams(BaseModel):
    """Query parameter validation for get_rfq_responses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConversationParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_conversation_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSupportedLanguagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_supported_languages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMarketDemandSignalsIdQueryParams(BaseModel):
    """Query parameter validation for get_market_demand_signals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRfqsIdQueryParams(BaseModel):
    """Query parameter validation for get_rfqs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRfqsIdQueryParams(BaseModel):
    """Query parameter validation for delete_rfqs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMarketDemandSignalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_market_demand_signals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCompanyCertificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_company_certifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCompaniesIdQueryParams(BaseModel):
    """Query parameter validation for get_companies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRfqResponsesIdQueryParams(BaseModel):
    """Query parameter validation for delete_rfq_responses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCompaniesIdQueryParams(BaseModel):
    """Query parameter validation for delete_companies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCompanyCertificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_company_certifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for get_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRfqAiMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_rfq_ai_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRfqAiMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_rfq_ai_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_product_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAiMatchQueriesIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_match_queries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiMatchQueriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_match_queries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAnalyticsEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_analytics_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetConversationsIdQueryParams(BaseModel):
    """Query parameter validation for get_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnalyticsEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_analytics_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBehavioralAnomalyFlagsIdQueryParams(BaseModel):
    """Query parameter validation for get_behavioral_anomaly_flags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBehavioralAnomalyFlagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_behavioral_anomaly_flags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConversationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFraudBlacklistIdQueryParams(BaseModel):
    """Query parameter validation for get_fraud_blacklist_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFraudBlacklistIdQueryParams(BaseModel):
    """Query parameter validation for delete_fraud_blacklist_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVerificationSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_verification_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVerificationSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_verification_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSystemAnnouncementsIdQueryParams(BaseModel):
    """Query parameter validation for get_system_announcements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSystemAnnouncementsIdQueryParams(BaseModel):
    """Query parameter validation for delete_system_announcements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
