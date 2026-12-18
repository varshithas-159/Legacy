# Component Guide & Specifications

Comprehensive specification for 5 verified application components:

## ActionServlet
- **Type / Role**: `CONTROLLER`
- **Architectural Layer**: `Request Routing & Controllers`
- **Technology**: `Struts`
- **Source Path**: `web.xml`
- **Purpose**: Front controller routing Struts actions
- **Dependencies**: UserAction, UserAction, UserActionPath

## UserAction
- **Type / Role**: `ACTION`
- **Architectural Layer**: `Request Routing & Controllers`
- **Technology**: `Struts`
- **Source Path**: `src/com/example/action/UserAction.java`
- **Purpose**: Processes user management requests
- **Dependencies**: UserService, UserService

## UserService
- **Type / Role**: `SERVICE`
- **Architectural Layer**: `Business Logic & Services`
- **Technology**: `Java`
- **Source Path**: `src/com/example/service/UserService.java`
- **Purpose**: Business logic for user operations
- **Dependencies**: UserDAO, UserDAO

## UserDAO
- **Type / Role**: `DAO`
- **Architectural Layer**: `Data Access & Persistence`
- **Technology**: `JDBC / H2`
- **Source Path**: `src/com/example/dao/UserDAO.java`
- **Purpose**: JDBC queries and updates for users
- **Dependencies**: H2 Database, H2 Database 2.2.224

## UserActionPath
- **Type / Role**: `CONTROLLER`
- **Architectural Layer**: `Request Routing & Controllers`
- **Technology**: `Java`
- **Source Path**: `/user.do`
- **Purpose**: CONTROLLER handling UserActionPath
- **Dependencies**: UserService
