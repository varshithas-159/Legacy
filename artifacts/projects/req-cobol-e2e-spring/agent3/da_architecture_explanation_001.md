# Legacy software project cobol-bank-demo- — Architectural Explanation & Analysis

## Architectural Style
**Primary Paradigm**: `Layered Multi-Tier Enterprise Architecture`

The system is organized into distinct hierarchical tiers: Presentation & Entry Routing, Business Logic Services, and Data Access interacting with persistence storage.

## Layered Architecture Breakdown
The system is organized into the following architectural tiers:

### 1. Application Components
Manages responsibilities for Application Components. Includes: BANKMAIN, SEEDDATA, BankApplication, DataSeeder

### 2. Databases & Storage
Manages responsibilities for Databases & Storage. Includes: H2 Database


## Component Communication Flow
Component interactions are governed by 24 verified relationships and 473 direct call invocations.

- **Invocation Pattern**: Synchronous direct subroutine calls and function invocations.
- **State Propagation**: Parameters passed through structured memory buffers / data transfer objects.
- **Error Handling**: Explicit return code checks and status flag propagation.

**Key Dependency Links:**
- `0000-MAIN` ➔ `1000-INIT` (`calls`)
- `0000-MAIN` ➔ `2000-MENU` (`calls`)
- `0000-MAIN` ➔ `9000-TERM` (`calls`)
- `1000-INIT` ➔ `1100-LOAD-NEXT-IDS` (`calls`)
- `2000-MENU` ➔ `3000-ACCT-MGMT` (`calls`)
- `2000-MENU` ➔ `4000-TXN-PROC` (`calls`)
- `2000-MENU` ➔ `5000-REPORTS` (`calls`)
- `2000-MENU` ➔ `6000-INQUIRY` (`calls`)
- `3000-ACCT-MGMT` ➔ `3100-OPEN-ACCT` (`calls`)
- `3000-ACCT-MGMT` ➔ `3200-CLOSE-ACCT` (`calls`)

## Dependency & Data Flow Analysis
The codebase contains 0 documented data flow trajectories:

- Inbound requests enter via root controllers and propagate down to business services before querying / persisting to data storage.

## Coupling & Cohesion Analysis
Evaluation of the 24 component relationships indicates structured coupling between domain calculation modules and data access routines. While functional cohesion within individual subroutines is high, global state structures and shared database tables create cross-module dependencies that should be decoupled during modernization.

## Architectural Strengths & Weaknesses
### Architectural Strengths
- Clear encapsulation of domain logic across 4 identified components.
- Centralized data access path with consistent transaction boundaries.
- Deterministic execution flow with low runtime complexity.
- High cohesion within core transaction processing units.

### Architectural Weaknesses & Bottlenecks
- [HIGH] Architectural Smell: Architectural Smell: Component 'BANKMAIN.cbl' directly depends on 35 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- [HIGH] Architectural Smell: Architectural Smell: Component 'DataSeeder.java' directly depends on 81 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- [MEDIUM] Architectural Smell: Architectural Smell: Component 'AccountController.java' directly depends on 11 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- [HIGH] Architectural Smell: Architectural Smell: Component 'BankingService.java' directly depends on 59 distinct external components. High fan-out makes the class fragile to changes across the codebase.
- [HIGH] Architectural Smell: Architectural Smell: Component 'BankingServiceTest.java' directly depends on 48 distinct external components. High fan-out makes the class fragile to changes across the codebase.

## Verified Architectural Risks
Identified 10 evidence-backed architectural risks:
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

## Modernization Readiness & Migration Considerations
### Modernization Recommendations
1. **Strangler Fig Pattern**: Incrementally wrap legacy entry points behind modern REST/gRPC API facades.
2. **Domain Service Decoupling**: Extract core domain services into standalone microservices or modular cloud functions.
3. **Database Schema Modernization**: Migrate shared relational tables into decoupled service-owned data stores.
4. **Automated Regression Testing**: Establish end-to-end regression test harnesses around extracted business rules before refactoring.