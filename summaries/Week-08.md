# Week 08 Summary

## Week Information
- Project: Inventory & E-commerce Management System
- Date Range: 13 March 2026 to 19 March 2026
- Phase: Core Development
- Weekly Focus: Order intake and customer workflows

## Summary of Daily Work
Week 08 focused on order intake and customer workflows. The work moved steadily across order creation service, customer profile model, and the team closed the week with follow-up work on payment status mapping. One of the biggest outcomes was that the team implemented order creation and order state progression.

## Features Completed
- Implemented order creation and order state progression
- Linked orders with customer profiles, addresses, and contact history
- Mapped payment checkpoints used by operations and support teams

## Bugs Fixed
- Resolved an issue discovered during the week's work: the first migration draft was stricter than the sample records already stored for customer profile model.
- Applied a follow-up fix path that aligned with the week's resolution strategy for customer profile model.

## Technical Challenges
- Order totals diverged when discounts and shipping costs were recalculated in multiple places.
- Kept the implementation aligned with the weekly focus on order intake and customer workflows while avoiding cross-module regressions.

## Learnings
- Financial calculations need one source of truth to avoid silent data drift.
- Database constraints are helpful, but production-grade systems also need application-level protection.

## Technologies Used
- Postman
- FastAPI
- PostgreSQL
- Pydantic
- Pytest
- Python

## Weekly Achievements
- Completed order creation service work with production-oriented validation.
- Improved reliability around customer profile model using the week's chosen solution approach.
- Prepared the next delivery step for payment status mapping without creating extra rework.
