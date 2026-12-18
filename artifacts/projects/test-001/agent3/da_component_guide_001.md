# Component Guide & Specifications

Comprehensive specification for 4 verified application components:

## AuthService
- **Type / Role**: `SECURITY`
- **Architectural Layer**: `Security & Authentication`
- **Technology**: `Python`
- **Source Path**: `Source Repository`
- **Purpose**: Handles authentication
- **Dependencies**: Database

## OrderService
- **Type / Role**: `SERVICE`
- **Architectural Layer**: `Business Logic & Services`
- **Technology**: `Java`
- **Source Path**: `Source Repository`
- **Purpose**: Processes orders
- **Dependencies**: AuthService, PostgreSQL Database

## auth.py
- **Type / Role**: `SECURITY`
- **Architectural Layer**: `Security & Authentication`
- **Technology**: `Python`
- **Source Path**: `src/auth.py`
- **Purpose**: SECURITY component in auth.py

## order.java
- **Type / Role**: `Component`
- **Architectural Layer**: `Application Components`
- **Technology**: `Java`
- **Source Path**: `src/order.java`
- **Purpose**: Component component in order.java
