# Week 04 Summary

## Week Information
- Project: Inventory & E-commerce Management System
- Date Range: 13 February 2026 to 19 February 2026
- Phase: Core Development
- Weekly Focus: Product master management

## Summary of Daily Work
Week 04 focused on product master management. The work moved steadily across product CRUD, category hierarchy, and the team closed the week with follow-up work on SKU rules. One of the biggest outcomes was that the team implemented product create, update, and archive flows.

## Features Completed
- Implemented product create, update, and archive flows
- Added category and brand relationships to product records
- Enforced SKU uniqueness and format validation

## Bugs Fixed
- Resolved an issue discovered during the week's work: a validation path allowed incomplete data to slip through while updating product CRUD.
- Applied a follow-up fix path that aligned with the week's resolution strategy for category hierarchy.

## Technical Challenges
- Duplicate SKU proposals appeared when archived items were edited and reactivated.
- Kept the implementation aligned with the weekly focus on product master management while avoiding cross-module regressions.

## Learnings
- Identifiers need lifecycle-aware rules, not just a single database constraint.
- Thin API layers and stronger service layers make inventory rules easier to reuse and test.

## Technologies Used
- SQLAlchemy
- Pydantic
- PostgreSQL
- Pytest
- FastAPI
- Python

## Weekly Achievements
- Completed product CRUD work with production-oriented validation.
- Improved reliability around category hierarchy using the week's chosen solution approach.
- Prepared the next delivery step for SKU rules without creating extra rework.
