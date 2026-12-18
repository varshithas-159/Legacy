# Business Domain & Workflow Guide

## Business Processes & Workflows
### UserRegistration
**Business Goal**: Register a new user account
**Execution Steps:**
1. Validate input
1. Hash password
1. Persist to H2 USERS table

## Core Business Rules
- **PasswordComplexity**: Passwords must be at least 8 characters
