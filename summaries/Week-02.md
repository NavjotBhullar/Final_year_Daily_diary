# Week 02 Summary

## Week Information
- Project: Inventory & E-commerce Management System
- Date Range: 30 January 2026 to 05 February 2026
- Phase: Project Understanding
- Weekly Focus: Architecture design and data modeling

## Summary of Daily Work
Week 02 focused on architecture design and data modeling. The work moved steadily across product master schema, warehouse model, and the team closed the week with follow-up work on order state model. One of the biggest outcomes was that the team drafted the ERD for products, stock, customers, and orders.

## Features Completed
- Drafted the ERD for products, stock, customers, and orders
- Separated catalog data from operational inventory data
- Outlined service boundaries for catalog, inventory, and order flows

## Bugs Fixed
- Resolved an issue discovered during the week's work: a few sample payloads were missing required fields, which made the first contract draft for warehouse model incomplete.
- Applied a follow-up fix path that aligned with the week's resolution strategy for warehouse model.

## Technical Challenges
- Several product attributes overlapped between the catalog view and warehouse requirements.
- Kept the implementation aligned with the weekly focus on architecture design and data modeling while avoiding cross-module regressions.

## Learnings
- Separating read-focused catalog data from stock data helps systems scale more predictably.
- Developers save time when they turn fuzzy requirements into explicit rules before writing tables or endpoints.

## Technologies Used
- FastAPI
- SQLAlchemy
- Docker
- PostgreSQL
- DBML
- Python

## Weekly Achievements
- Completed product master schema work with production-oriented validation.
- Improved reliability around warehouse model using the week's chosen solution approach.
- Prepared the next delivery step for order state model without creating extra rework.
