import uuid
from datetime import datetime
from sqlalchemy import Column, String, Numeric, Integer, Boolean, DateTime, ForeignKey, Text, JSON
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

def generate_uuid():
    return str(uuid.uuid4())

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    profile = relationship("UserProfile", back_populates="user", uselist=False)

class UserProfile(Base):
    __tablename__ = "user_profiles"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), unique=True)

    annual_income = Column(Numeric(15, 2))
    monthly_spend = Column(Numeric(15, 2))
    fuel_spend = Column(Numeric(15, 2))
    travel_spend = Column(Numeric(15, 2))
    dining_spend = Column(Numeric(15, 2))
    online_spend = Column(Numeric(15, 2))
    international_spend = Column(Numeric(15, 2))

    credit_score = Column(Integer)
    salary_mode = Column(Boolean, default=False)

    fee_tolerance = Column(String(50))
    reward_preference = Column(String(50))
    travel_frequency = Column(String(50))
    existing_cards = Column(JSONB, default=list)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    user = relationship("User", back_populates="profile")

class Card(Base):
    __tablename__ = "cards"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    issuer = Column(String(100))
    network = Column(String(50))
    name = Column(String(255))
    card_type = Column(String(50))
    annual_fee = Column(Numeric(10, 2))
    joining_fee = Column(Numeric(10, 2))
    forex_markup = Column(Numeric(5, 2))
    reward_program = Column(String(100))
    base_reward_rate = Column(Numeric(5, 4))
    reward_cap = Column(Numeric(10, 2))
    milestone_logic = Column(JSONB)
    domestic_lounge_count = Column(Integer)
    international_lounge_count = Column(Integer)
    fuel_surcharge_waiver = Column(Boolean)
    income_requirement = Column(Numeric(15, 2))
    credit_score_requirement = Column(Integer)
    city_restrictions = Column(JSONB)
    is_active = Column(Boolean, default=True)
    metadata_json = Column(JSONB)

class Offer(Base):
    __tablename__ = "offers"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    merchant = Column(String(255))
    issuer = Column(String(100))
    network = Column(String(50))
    discount_type = Column(String(50))
    discount_value = Column(Numeric(10, 4))
    max_discount = Column(Numeric(10, 2))
    min_spend = Column(Numeric(10, 2))
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    eligibility_json = Column(JSONB)
    is_active = Column(Boolean, default=True)

class Recommendation(Base):
    __tablename__ = "recommendations"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    transaction_json = Column(JSONB)
    recommendation_json = Column(JSONB)
    audit_json = Column(JSONB)
    created_at = Column(DateTime, default=datetime.utcnow)

class Feedback(Base):
    __tablename__ = "feedback"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    recommendation_id = Column(UUID(as_uuid=True), ForeignKey("recommendations.id"))
    helpful = Column(Boolean)
    selected_card = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)

class AnalyticsEvent(Base):
    __tablename__ = "analytics_events"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    event_name = Column(String(255))
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    payload = Column(JSONB)
    created_at = Column(DateTime, default=datetime.utcnow)
