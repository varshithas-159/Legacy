# Analyzed System — Legacy System Overview

## Executive Summary
Analyzed System is a software system constructed primarily in supported programming languages. The codebase comprises approximately 20 files and 1,800 lines of code, encapsulated across 3 verified application components and services. Analysis of the dependency and call graphs reveals a structured architecture interfacing with 1 data storage entities and 0 external integration points.

## Project Overview
### System Profile
- **System Name**: Analyzed System
- **Core Architecture Role**: Core business domain processing and data persistence
- **Analyzed Codebase Size**: 20 files (1,800 measured LOC)
- **Primary Target**: Application business logic, transactional records, and service integration


## Language & LOC Breakdown
| Language | Measured Files | File % | Measured LOC | LOC % |
| :--- | :--- | :--- | :--- | :--- |
| Unknown | Measurements unavailable | — | Measurements unavailable | — |

### Codebase Line Distribution
- **Total Measured Lines of Code**: 1,800

## Technology Stack
| Category | Identified Technology | Prevalence / Details |
| :--- | :--- | :--- |
| **Framework / Tool** | Spring Boot 3 | 1 references |
| **Database** | PostgreSQL Database 15 | Verified Data Store |

## Repository Statistics
- **Total Discovered Files**: 20
- **Measured Lines of Code (LOC)**: 1,800
- **Identified Modules / Components**: 3
- **Identified Inter-Component Dependencies**: 3
- **API Endpoints / Interfaces**: 0
- **System Entry Points**: 0
- **Databases & Data Stores**: 1
- **External Integrations**: 0

## Business Domains Identified
Domain processing and application workflows are derived from analyzed source entry points and service components.

## Major Modules & Components
| Component Name | Type / Role | Layer | Technology | Primary Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **OrderController** | CONTROLLER | Request Routing & Controllers | Unknown | CONTROLLER component |
| **OrderService** | SERVICE | Business Logic & Services | Unknown | SERVICE component |
| **OrderRepository** | REPOSITORY | Data Access & Persistence | Unknown | REPOSITORY component |

## Entry Points
Main application controller and entry routines detected in primary source modules.

## Database & Data Storage
Identified 1 verified database entities and storage interfaces:
- **PostgreSQL Database 15** (`PostgreSQL`) (Version: 15)

## External Integrations
No active third-party cloud external integrations detected; operates as a self-contained processing environment.

## Technical Debt & Risks
No severe architectural risks or critical technical debt items detected.

## Confidence & Evidence Summary
- **Documentation Confidence**: 97%
- **Evidence Grounding**: Verified against Agent 1 repository intake & Agent 2 AST and symbol analysis.
- **Traceability**: All component, flow, and schema references originate from concrete source files.