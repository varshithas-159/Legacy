# Test System — Legacy System Overview

## Executive Summary
Test System is a software system constructed primarily in Python, Java. The codebase comprises approximately 100 files and unmeasured lines of code, encapsulated across 4 verified application components and services. Analysis of the dependency and call graphs reveals a structured architecture interfacing with 1 data storage entities and 1 external integration points.

## Project Overview
### System Profile
- **System Name**: Test System
- **Core Architecture Role**: Core business domain processing and data persistence
- **Analyzed Codebase Size**: 100 files (LOC unavailable / not measured)
- **Primary Target**: Application business logic, transactional records, and service integration


## Language & LOC Breakdown
| Language | Measured Files | File % | Measured LOC | LOC % |
| :--- | :--- | :--- | :--- | :--- |
| **Python** | 50 | — | — | — |
| **Java** | 30 | — | — | — |

### Codebase Line Distribution
- Lines-of-code measurements unavailable in intake inventory.

## Technology Stack
| Category | Identified Technology | Prevalence / Details |
| :--- | :--- | :--- |
| **Language** | Python | 50 files / 0 LOC |
| **Language** | Java | 30 files / 0 LOC |
| **Framework / Tool** | Spring Boot | 1 references |
| **Database** | PostgreSQL Database | Verified Data Store |

## Repository Statistics
- **Total Discovered Files**: 100
- **Measured Lines of Code (LOC)**: Unavailable / Not measured
- **Identified Modules / Components**: 4
- **Identified Inter-Component Dependencies**: 3
- **API Endpoints / Interfaces**: 2
- **System Entry Points**: 1
- **Databases & Data Stores**: 1
- **External Integrations**: 1

## Business Domains Identified
The following core business processes and domain workflows were extracted from code execution paths:
- **PlaceOrder** (Actors: Customer, System): Customer places a new order

## Major Modules & Components
| Component Name | Type / Role | Layer | Technology | Primary Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **AuthService** | SECURITY | Security & Authentication | Python | Handles authentication |
| **OrderService** | SERVICE | Business Logic & Services | Java | Processes orders |
| **auth.py** | SECURITY | Security & Authentication | Python | SECURITY component in auth.py |
| **order.java** | Component | Application Components | Java | Component component in order.java |

## Entry Points
Identified 1 distinct application entry points and invocation handlers:
- **AuthAPI** (`API Endpoint`): Routed to ``

## Database & Data Storage
Identified 1 verified database entities and storage interfaces:
- **PostgreSQL Database** (`PostgreSQL`)

## External Integrations
The system connects with 1 external services and boundary interfaces:
- **PaymentGateway** (THIRD_PARTY): Protocol `HTTP/REST`

## Technical Debt & Risks
### Technical Debt Items (1)
- **TIGHT_COUPLING**: AuthService tightly coupled to database

### Architectural Risks (2)
- **[MEDIUM] Architecture Debt: Tight Coupling** (`TIGHT_COUPLING`) [Source: agent2]: AuthService tightly coupled to database
- **[HIGH] Risk: Database is single point of failure** (`SINGLE_POINT_OF_FAILURE`) [Source: agent2]: Database is single point of failure

## Confidence & Evidence Summary
- **Documentation Confidence**: 88%
- **Evidence Grounding**: Verified against Agent 1 repository intake & Agent 2 AST and symbol analysis.
- **Traceability**: All component, flow, and schema references originate from concrete source files.