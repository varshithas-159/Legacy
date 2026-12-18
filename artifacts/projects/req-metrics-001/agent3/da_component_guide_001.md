# Component Guide & Specifications

Comprehensive specification for 3 verified application components:

## BillingController
- **Type / Role**: `CONTROLLER`
- **Architectural Layer**: `Request Routing & Controllers`
- **Technology**: `Java`
- **Source Path**: `src/controllers/BillingController.java`
- **Purpose**: CONTROLLER component
- **Dependencies**: BillingService, BillingService

## BillingService
- **Type / Role**: `SERVICE`
- **Architectural Layer**: `Business Logic & Services`
- **Technology**: `Java`
- **Source Path**: `src/services/BillingService.java`
- **Purpose**: SERVICE component
- **Dependencies**: BillingRepository, BillingRepository

## BillingRepository
- **Type / Role**: `REPOSITORY`
- **Architectural Layer**: `Data Access & Persistence`
- **Technology**: `Java`
- **Source Path**: `src/repositories/BillingRepository.java`
- **Purpose**: REPOSITORY component
- **Dependencies**: PostgreSQL Database 15.2
