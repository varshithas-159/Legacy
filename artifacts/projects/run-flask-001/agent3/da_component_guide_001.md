# Component Guide & Specifications

Comprehensive specification for 4 verified application components:

## InventoryRoutes
- **Type / Role**: `Flask Blueprint`
- **Architectural Layer**: `Application Components`
- **Technology**: `Python/Flask`
- **Source Path**: `src/routes/inventory.py`
- **Purpose**: Handles inventory HTTP endpoints
- **Dependencies**: InventoryService, SQLite Database

## InventoryService
- **Type / Role**: `Service`
- **Architectural Layer**: `Business Logic & Services`
- **Technology**: `Python`
- **Source Path**: `src/services/inventory_service.py`
- **Purpose**: Business logic for inventory tracking
- **Dependencies**: ProductRepository, SQLite Database

## ProductRepository
- **Type / Role**: `Repository`
- **Architectural Layer**: `Data Access & Persistence`
- **Technology**: `Python/SQLAlchemy`
- **Source Path**: `src/db/product_repo.py`
- **Purpose**: Direct DB operations for products
- **Dependencies**: SQLite Database

## FlaskWSGIApp
- **Type / Role**: `Component`
- **Architectural Layer**: `Application Components`
- **Technology**: `Python`
- **Source Path**: `src/app.py`
- **Purpose**: Component handling FlaskWSGIApp
- **Dependencies**: InventoryRoutes, SQLite Database
