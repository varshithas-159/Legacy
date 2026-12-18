# Business Domain & Workflow Guide

## Business Processes & Workflows
### InvoiceGenerationWorkflow
**Business Goal**: Generate monthly invoices
**Actors**: BillingSystem, Customer
**Execution Steps:**
1. Fetch unbilled transactions
1. Calculate totals
1. Persist invoice

## Core Business Rules
- **TaxCalculationRule**: Apply standard VAT on gross total
- **LatePaymentFeeRule**: Add 2% surcharge after 30 days
