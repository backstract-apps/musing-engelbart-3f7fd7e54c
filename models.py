from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class AiMatchQueries(Base):
    __tablename__ = "ai_match_queries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    querying_user_id = Column(Integer)
    querying_company_id = Column(Integer, nullable=True)
    query_text = Column(String)
    product_category = Column(String, nullable=True)
    destination_country = Column(String, nullable=True)
    quantity = Column(Integer, nullable=True)
    certifications_required = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AiMatchResults(Base):
    __tablename__ = "ai_match_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    query_id = Column(Integer)
    matched_company_id = Column(Integer)
    match_score = Column(Float)
    match_rank = Column(Integer)
    match_reason = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AnalyticsEvents(Base):
    __tablename__ = "analytics_events"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    company_id = Column(Integer, nullable=True)
    event_type = Column(String)
    entity_type = Column(String, nullable=True)
    entity_id = Column(Integer, nullable=True)
    metadata = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class BehavioralAnomalyFlags(Base):
    __tablename__ = "behavioral_anomaly_flags"

    id = Column(Integer, primary_key=True, autoincrement=True)
    flagged_user_id = Column(Integer)
    flagged_company_id = Column(Integer, nullable=True)
    anomaly_type = Column(String)
    anomaly_detail = Column(String, nullable=True)
    risk_score = Column(Float, nullable=True)
    is_resolved = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Companies(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    legal_name = Column(String)
    trade_name = Column(String, nullable=True)
    country = Column(String)
    industry_category = Column(String, nullable=True)
    verification_status = Column(String)
    trust_score = Column(Integer)
    description = Column(String, nullable=True)
    website = Column(String, nullable=True)
    founded_year = Column(Integer, nullable=True)
    employee_count = Column(String, nullable=True)
    annual_revenue_range = Column(String, nullable=True)
    logo_url = Column(String, nullable=True)
    banner_url = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CompanyCertifications(Base):
    __tablename__ = "company_certifications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(Integer)
    certification_name = Column(String)
    issued_by = Column(String, nullable=True)
    issue_date = Column(String, nullable=True)
    expiry_date = Column(String, nullable=True)
    document_url = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ConversationParticipants(Base):
    __tablename__ = "conversation_participants"

    id = Column(Integer, primary_key=True, autoincrement=True)
    conversation_id = Column(Integer)
    user_id = Column(Integer)
    joined_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Conversations(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    rfq_id = Column(Integer, nullable=True)
    product_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class FraudBlacklist(Base):
    __tablename__ = "fraud_blacklist"

    id = Column(Integer, primary_key=True, autoincrement=True)
    entity_type = Column(String)
    entity_value = Column(String)
    reason = Column(String, nullable=True)
    added_by_user_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class FraudReports(Base):
    __tablename__ = "fraud_reports"

    id = Column(Integer, primary_key=True, autoincrement=True)
    reported_by_user_id = Column(Integer)
    reported_company_id = Column(Integer, nullable=True)
    reported_user_id = Column(Integer, nullable=True)
    report_reason = Column(String)
    description = Column(String, nullable=True)
    evidence_url = Column(String, nullable=True)
    status = Column(String)
    reviewed_by_user_id = Column(Integer, nullable=True)
    reviewed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class MarketDemandSignals(Base):
    __tablename__ = "market_demand_signals"

    id = Column(Integer, primary_key=True, autoincrement=True)
    product_category = Column(String)
    region = Column(String)
    signal_date = Column(String)
    demand_index = Column(Float, nullable=True)
    rfq_volume = Column(Integer, nullable=True)
    avg_target_price = Column(Float, nullable=True)
    currency = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Messages(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    conversation_id = Column(Integer)
    sender_user_id = Column(Integer)
    receiver_user_id = Column(Integer, nullable=True)
    rfq_id = Column(Integer, nullable=True)
    content = Column(String)
    original_language = Column(String, nullable=True)
    translated_content = Column(String, nullable=True)
    is_ai_suggested = Column(Integer)
    is_read = Column(Integer)
    attachment_url = Column(String, nullable=True)
    attachment_type = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ProductAiTags(Base):
    __tablename__ = "product_ai_tags"

    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer)
    tag = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ProductCategories(Base):
    __tablename__ = "product_categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    parent_id = Column(Integer, nullable=True)
    name = Column(String)
    slug = Column(String)
    description = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ProductCertifications(Base):
    __tablename__ = "product_certifications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer)
    certification_name = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ProductImages(Base):
    __tablename__ = "product_images"

    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer)
    image_url = Column(String)
    sort_order = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Products(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(Integer)
    name = Column(String)
    description = Column(String, nullable=True)
    hs_code = Column(String, nullable=True)
    category = Column(String)
    subcategory = Column(String, nullable=True)
    moq = Column(Integer)
    price_min = Column(Float, nullable=True)
    price_max = Column(Float, nullable=True)
    currency = Column(String, nullable=True)
    lead_time_days = Column(Integer, nullable=True)
    status = Column(String)
    ai_generated_description = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RfqAiMatches(Base):
    __tablename__ = "rfq_ai_matches"

    id = Column(Integer, primary_key=True, autoincrement=True)
    rfq_id = Column(Integer)
    matched_company_id = Column(Integer)
    ai_match_score = Column(Float, nullable=True)
    match_reason = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RfqResponses(Base):
    __tablename__ = "rfq_responses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    rfq_id = Column(Integer)
    supplier_company_id = Column(Integer)
    responded_by_user_id = Column(Integer)
    unit_price = Column(Float, nullable=True)
    currency = Column(String, nullable=True)
    lead_time_days = Column(Integer, nullable=True)
    payment_terms = Column(String, nullable=True)
    sample_available = Column(Integer, nullable=True)
    notes = Column(String, nullable=True)
    ai_value_score = Column(Float, nullable=True)
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Rfqs(Base):
    __tablename__ = "rfqs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    requester_company_id = Column(Integer)
    created_by_user_id = Column(Integer)
    product_name = Column(String)
    description = Column(String, nullable=True)
    quantity = Column(Integer)
    target_price = Column(Float, nullable=True)
    currency = Column(String, nullable=True)
    incoterm = Column(String, nullable=True)
    destination_country = Column(String, nullable=True)
    urgency_level = Column(String)
    status = Column(String)
    deadline_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SupportedLanguages(Base):
    __tablename__ = "supported_languages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    language_code = Column(String)
    language_name = Column(String)
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SystemAnnouncements(Base):
    __tablename__ = "system_announcements"

    id = Column(Integer, primary_key=True, autoincrement=True)
    created_by_user_id = Column(Integer)
    title = Column(String)
    body = Column(String)
    target_role = Column(String, nullable=True)
    is_active = Column(Integer)
    published_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    expires_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class VerificationSubmissions(Base):
    __tablename__ = "verification_submissions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(Integer)
    submitted_by_user_id = Column(Integer)
    reviewed_by_user_id = Column(Integer, nullable=True)
    business_registration_url = Column(String, nullable=True)
    tax_certificate_url = Column(String, nullable=True)
    trade_license_url = Column(String, nullable=True)
    bank_reference_url = Column(String, nullable=True)
    ai_prescreening_notes = Column(String, nullable=True)
    review_notes = Column(String, nullable=True)
    status = Column(String)
    submitted_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    reviewed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


