# Legacy software project cobol-bank-demo- — Legacy System Overview

## Executive Summary
Legacy software project cobol-bank-demo- is a software system constructed primarily in COBOL, Java, Markdown. The codebase comprises approximately 22 files and 4,377 lines of code, encapsulated across 4 verified application components and services. Analysis of the dependency and call graphs reveals a structured architecture interfacing with 1 data storage entities and 0 external integration points.

## Project Overview
### System Profile
- **System Name**: Legacy software project cobol-bank-demo-
- **Core Architecture Role**: Core business domain processing and data persistence
- **Analyzed Codebase Size**: 22 files (4,377 measured LOC)
- **Primary Target**: Application business logic, transactional records, and service integration


## Language & LOC Breakdown
| Language | Measured Files | File % | Measured LOC | LOC % |
| :--- | :--- | :--- | :--- | :--- |
| **COBOL** | 2 | 9.1% | 2,821 | 64.5% |
| **Java** | 14 | 63.6% | 1,152 | 26.3% |
| **Markdown** | 1 | 4.5% | 166 | 3.8% |
| **Shell Script** | 1 | 4.5% | 157 | 3.6% |
| **XML** | 1 | 4.5% | 47 | 1.1% |
| **Properties / Config** | 2 | 9.1% | 21 | 0.5% |
| **Make** | 1 | 4.5% | 13 | 0.3% |

### Codebase Line Distribution
- **Total Measured Lines of Code**: 4,377
- **Executable Code Lines**: 4,377
- **Comment Lines**: 70
- **Blank Lines**: 433

## Technology Stack
| Category | Identified Technology | Prevalence / Details |
| :--- | :--- | :--- |
| **Language** | COBOL | 2 files / 2821 LOC |
| **Language** | Java | 14 files / 1152 LOC |
| **Language** | Markdown | 1 files / 166 LOC |
| **Language** | Shell Script | 1 files / 157 LOC |
| **Language** | XML | 1 files / 47 LOC |
| **Language** | Properties / Config | 2 files / 21 LOC |
| **Language** | Make | 1 files / 13 LOC |
| **Framework / Tool** | COBOL | 2 references |
| **Framework / Tool** | Java | 14 references |
| **Framework / Tool** | Spring Boot | 1 references |
| **Database** | H2 Database | Verified Data Store |

## Repository Statistics
- **Total Discovered Files**: 22
- **Measured Lines of Code (LOC)**: 4,377
- **Identified Modules / Components**: 4
- **Identified Inter-Component Dependencies**: 24
- **API Endpoints / Interfaces**: 8
- **System Entry Points**: 3
- **Databases & Data Stores**: 1
- **External Integrations**: 0

## Business Domains Identified
Domain processing and application workflows are derived from analyzed source entry points and service components.

## Major Modules & Components
| Component Name | Type / Role | Layer | Technology | Primary Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **BANKMAIN** | Component | Application Components | COBOL | Component handling BANKMAIN |
| **SEEDDATA** | Component | Application Components | COBOL | Component handling SEEDDATA |
| **BankApplication** | Component | Application Components | Java | Component handling BankApplication |
| **DataSeeder** | Component | Application Components | Java | Component identified in symbol analysis |

## Entry Points
Identified 3 distinct application entry points and invocation handlers:
- **BANKMAIN** (`COBOL_PROGRAM`): Routed to `BANKMAIN`
- **SEEDDATA** (`COBOL_PROGRAM`): Routed to `SEEDDATA`
- **BankApplication** (`SPRING_BOOT_APPLICATION`): Routed to `BankApplication`

## Database & Data Storage
Identified 1 verified database entities and storage interfaces:
- **H2 Database** (`H2`)

## External Integrations
No active third-party cloud external integrations detected; operates as a self-contained processing environment.

## Technical Debt & Risks
### Technical Debt Items (5)
- **MODERATE_COMPLEXITY**: File BANKMAIN.cbl has 41 symbols
- **ARCHITECTURAL_SMELL**: Component 'BANKMAIN.cbl' directly depends on 35 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- **MODERNIZATION_DEBT**: 
- **MODERNIZATION_DEBT**: 
- **MODERNIZATION_DEBT**: 

### Architectural Risks (10)
- **[HIGH] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: Component 'BANKMAIN.cbl' directly depends on 35 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- **[HIGH] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: Component 'DataSeeder.java' directly depends on 81 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- **[MEDIUM] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: Component 'AccountController.java' directly depends on 11 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- **[HIGH] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: Component 'BankingService.java' directly depends on 59 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- **[HIGH] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: Component 'BankingServiceTest.java' directly depends on 48 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- **[HIGH] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: File 'BANKMAIN.cbl' contains 1775 lines of code, 1 classes, and 40 functions/methods. This violates the Single Responsibility Principle (SRP).
- **[HIGH] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: File 'SEEDDATA.cbl' contains 1275 lines of code, 1 classes, and 8 functions/methods. This violates the Single Responsibility Principle (SRP).
- **[MEDIUM] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: The system has 473 call graph edges indicating complex inter-component dependencies.
- **[LOW] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: Identified 3 entry points (main, endpoints, handlers) that serve as system interfaces.
- **[LOW] Architectural Smell: Architectural Smell** (`ARCHITECTURAL_SMELL`) [Source: agent2]: System exposes 8 API endpoints that will need to be preserved in modern architecture.

## Confidence & Evidence Summary
- **Documentation Confidence**: 98%
- **Evidence Grounding**: Verified against Agent 1 repository intake & Agent 2 AST and symbol analysis.
- **Traceability**: All component, flow, and schema references originate from concrete source files.