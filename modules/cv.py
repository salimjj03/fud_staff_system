#!/usr/bin/env python3
"""
academic cv models
"""
from datetime import datetime, timedelta
from sqlalchemy import Column, String, Text, Integer, Boolean, Date, ForeignKey, DateTime
from modules.base import DB_base, Base

class AcademicCV(Base, DB_base):
    """
    Main academic CV record
    """
    __tablename__ = "academic_cvs"

    title = Column(String(255), nullable=False)
    user_id = Column(String(60), ForeignKey("users.id"), nullable=True)


class PersonalInformation(Base, DB_base):
    """
    Personal information
    """
    __tablename__ = "personal_information"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(50), nullable=True)
    address = Column(Text, nullable=True)
    orcid_researcher_id = Column(String(100), nullable=True, unique=True)
    professional_website = Column(String(255), nullable=True)


class Degree(Base, DB_base):
    """
    Degrees in chronological order
    """
    __tablename__ = "degrees"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    degree_type = Column(String(100), nullable=False)
    institution = Column(String(255), nullable=False)
    year_awarded = Column(Integer, nullable=True)
    thesis_dissertation_title = Column(Text, nullable=True)
    supervisors = Column(Text, nullable=True)
    verified_status = Column(Boolean, default=False, nullable=False)


class Certification(Base, DB_base):
    """
    Certifications and professional qualifications
    """
    __tablename__ = "certifications"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    name = Column(String(255), nullable=False)
    issuing_organization = Column(String(255), nullable=True)
    date_issued = Column(Date, nullable=True)
    expiry_date = Column(Date, nullable=True)
    credential_id = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)


class AcademicAppointment(Base, DB_base):
    """
    Current academic appointments
    """
    __tablename__ = "academic_appointments"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    institution = Column(String(255), nullable=False)
    rank = Column(String(100), nullable=True)
    department = Column(String(255), nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    is_current = Column(Boolean, default=True, nullable=False)


class PreviousPosition(Base, DB_base):
    """
    Previous academic positions
    """
    __tablename__ = "previous_positions"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    institution = Column(String(255), nullable=False)
    rank = Column(String(100), nullable=True)
    department = Column(String(255), nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    description = Column(Text, nullable=True)


class ResearchOutput(Base, DB_base):
    """
    Research outputs
    """
    __tablename__ = "research_outputs"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    output_type = Column(String(100), nullable=False)
    title = Column(String(255), nullable=False)
    authors = Column(Text, nullable=True)
    publisher_journal = Column(String(255), nullable=True)
    publication_year = Column(Integer, nullable=True)
    doi = Column(String(255), nullable=True)
    url = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)


class GrantFunding(Base, DB_base):
    """
    Grants and funding
    """
    __tablename__ = "grant_funding"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    project_title = Column(String(255), nullable=False)
    role = Column(String(100), nullable=False)
    funding_amount = Column(String(100), nullable=True)
    funding_source = Column(String(255), nullable=True)
    project_period_start = Column(Date, nullable=True)
    project_period_end = Column(Date, nullable=True)
    description = Column(Text, nullable=True)


class TeachingExperience(Base, DB_base):
    """
    Teaching experience
    """
    __tablename__ = "teaching_experience"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    experience_type = Column(String(100), nullable=False)
    title = Column(String(255), nullable=False)
    institution = Column(String(255), nullable=True)
    department = Column(String(255), nullable=True)
    year = Column(Integer, nullable=True)
    level = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)


class ProfessionalService(Base, DB_base):
    """
    Professional service
    """
    __tablename__ = "professional_service"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    service_type = Column(String(100), nullable=False)
    organization = Column(String(255), nullable=True)
    role = Column(String(255), nullable=True)
    level = Column(String(100), nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    description = Column(Text, nullable=True)


class AwardHonor(Base, DB_base):
    """
    Awards and honors
    """
    __tablename__ = "awards_honors"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    award_type = Column(String(100), nullable=False)
    title = Column(String(255), nullable=False)
    awarding_body = Column(String(255), nullable=True)
    year_awarded = Column(Integer, nullable=True)
    description = Column(Text, nullable=True)


class MediaOutreach(Base, DB_base):
    """
    Media and outreach
    """
    __tablename__ = "media_outreach"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    outreach_type = Column(String(100), nullable=False)
    title = Column(String(255), nullable=False)
    platform = Column(String(255), nullable=True)
    event_date = Column(Date, nullable=True)
    url = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)


class SkillExpertise(Base, DB_base):
    """
    Skills and expertise
    """
    __tablename__ = "skills_expertise"

    cv_id = Column(String(60), ForeignKey("academic_cvs.id"), nullable=False)
    staff_id = Column(String(60), ForeignKey("staff.id"), nullable=True)
    skill_type = Column(String(100), nullable=False)
    name = Column(String(255), nullable=False)
    proficiency = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)