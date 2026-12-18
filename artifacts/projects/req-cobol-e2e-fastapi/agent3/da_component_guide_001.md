# Component Guide & Specifications

Comprehensive specification for 4 verified application components:

## BANKMAIN
- **Type / Role**: `Component`
- **Architectural Layer**: `Application Components`
- **Technology**: `COBOL`
- **Source Path**: `BANKMAIN.cbl`
- **Purpose**: Component handling BANKMAIN
- **Dependencies**: H2 Database

## SEEDDATA
- **Type / Role**: `Component`
- **Architectural Layer**: `Application Components`
- **Technology**: `COBOL`
- **Source Path**: `SEEDDATA.cbl`
- **Purpose**: Component handling SEEDDATA
- **Dependencies**: H2 Database

## BankApplication
- **Type / Role**: `Component`
- **Architectural Layer**: `Application Components`
- **Technology**: `Java`
- **Source Path**: `bank-modern/src/main/java/com/fnb/bank/BankApplication.java`
- **Purpose**: Component handling BankApplication
- **Dependencies**: H2 Database

## DataSeeder
- **Type / Role**: `Component`
- **Architectural Layer**: `Application Components`
- **Technology**: `Java`
- **Source Path**: `bank-modern/src/main/java/com/fnb/bank/DataSeeder.java`
- **Purpose**: Component identified in symbol analysis
- **Dependencies**: H2 Database
