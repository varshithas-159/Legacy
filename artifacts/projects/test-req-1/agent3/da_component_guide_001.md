# Component Guide & Specifications

Comprehensive specification for 9 verified application components:

## action
- **Type / Role**: `CONTROLLER`
- **Architectural Layer**: `Request Routing & Controllers`
- **Technology**: `XML`
- **Source Path**: `C:\Users\admin\Downloads\Legacy_final\tests\javaee-legacy-app-example-master\app-web/WebRoot/WEB-INF/web.xml`
- **Purpose**: CONTROLLER handling *.do
- **Dependencies**: ActionServlet, RegistrationBean, RegistrationEJB, MyLoginModule, MyPrincipal

## ActionServlet
- **Type / Role**: `CONTROLLER`
- **Architectural Layer**: `Request Routing & Controllers`
- **Technology**: `XML`
- **Source Path**: `C:\Users\admin\Downloads\Legacy_final\tests\javaee-legacy-app-example-master\app-web/WebRoot/WEB-INF/web.xml`
- **Purpose**: CONTROLLER handling *.do
- **Dependencies**: action, RegisterAction, SecureAction

## RegisterAction
- **Type / Role**: `CONTROLLER`
- **Architectural Layer**: `Request Routing & Controllers`
- **Technology**: `XML`
- **Source Path**: `C:\Users\admin\Downloads\Legacy_final\tests\javaee-legacy-app-example-master\app-web/WebRoot/WEB-INF/struts-config.xml`
- **Purpose**: CONTROLLER handling /register
- **Dependencies**: RegistrationBean, RegistrationEJB, MyLoginModule, MyPrincipal

## RegistrationBean
- **Type / Role**: `SERVICE`
- **Architectural Layer**: `Business Logic & Services`
- **Technology**: `Java`
- **Source Path**: `app-ejb/src/com/example/RegistrationBean.java`
- **Purpose**: SERVICE identified in symbol analysis

## RegistrationEJB
- **Type / Role**: `SERVICE`
- **Architectural Layer**: `Business Logic & Services`
- **Technology**: `Java`
- **Source Path**: `app-ejb/src/com/example/RegistrationEJB.java`
- **Purpose**: SERVICE identified in symbol analysis

## RegistrationHome
- **Type / Role**: `Component`
- **Architectural Layer**: `Application Components`
- **Technology**: `Java`
- **Source Path**: `app-ejb/src/com/example/RegistrationHome.java`
- **Purpose**: Component identified in symbol analysis

## MyLoginModule
- **Type / Role**: `SECURITY`
- **Architectural Layer**: `Security & Authentication`
- **Technology**: `Java`
- **Source Path**: `app-ejb/src/com/example/jaas/MyLoginModule.java`
- **Purpose**: SECURITY identified in symbol analysis

## MyPrincipal
- **Type / Role**: `SECURITY`
- **Architectural Layer**: `Security & Authentication`
- **Technology**: `Java`
- **Source Path**: `app-ejb/src/com/example/jaas/MyPrincipal.java`
- **Purpose**: SECURITY identified in symbol analysis

## SecureAction
- **Type / Role**: `CONTROLLER`
- **Architectural Layer**: `Request Routing & Controllers`
- **Technology**: `Java`
- **Source Path**: `app-web/src/com/example/SecureAction.java`
- **Purpose**: CONTROLLER identified in symbol analysis
- **Dependencies**: RegistrationBean, RegistrationEJB, MyLoginModule, MyPrincipal
