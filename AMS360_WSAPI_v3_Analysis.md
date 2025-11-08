# AMS360 WSAPI v3 API Analysis

## Overview
AMS360 WSAPI (Web Service API) v3 is a comprehensive SOAP-based API provided by Vertafore for integrating with AMS360 insurance management systems. The API provides extensive functionality for managing insurance agency operations.

## API Endpoint
- **Base URL**: `https://wsapi.ams360.com/v3/WSAPIService.svc`
- **Protocol**: SOAP (XML-based)
- **Namespace**: `https://wsapi.ams360.com/v3.0`

## Authentication
The API uses a Login-based authentication system with the following required parameters:

### Login Request Structure
```xml
<LoginRequest>
    <AgencyNo>string</AgencyNo>          <!-- Required: AMS360 agency number -->
    <LoginId>string</LoginId>            <!-- Required: WSAPI user ID -->
    <Password>string</Password>          <!-- Required: WSAPI password -->
    <EmployeeCode>string</EmployeeCode>  <!-- Optional: Employee code for security -->
</LoginRequest>
```

## API Categories & Operations

### 1. **Agency Management**
- `AgencyInfoGet` - Retrieves agency information
- `AMS360AgencyUrlGet` - Gets agency URL information

### 2. **Customer Management**
- `CustomerActivityInsert` - Insert customer activities
- `CustomerDelete` - Delete customer records
- `CustomerGet` - Retrieve customer by ID
- `CustomerGetByCustomerNumber` - Get customer by number
- `CustomerGetListAll` - Get all customers
- `CustomerGetListByLastNamePrefix` - Search customers by last name
- `CustomerGetListByPhoneNumber` - Search customers by phone
- `CustomerInsert` - Create new customer
- `CustomerNoteInsert` - Add customer notes
- `CustomerSuspenseInsert` - Create customer suspense items
- `CustomerUpdate` - Update customer information

### 3. **Policy Management**
- `PolicyGet` - Retrieve policy by ID and date
- `PolicyGetListByCustomerId` - Get policies for a customer
- `PolicyGetListByCustomerNumber` - Get policies by customer number
- `PolicyGetListByPolicyNumber` - Search policies by number
- `PolicyInsert` - Create new policy
- `PolicyUpdate` - Update policy information
- `PolicyDelete` - Delete policy
- `PolicyEndorse` - Create policy endorsement
- `PolicyRenew` - Renew policy
- `PolicyCorrect` - Correct policy without new transaction

### 4. **Policy Contacts**
- `PolicyContactGet` - Get policy contact information
- `PolicyContactGetList` - List policy contacts
- `PolicyContactInsert` - Add policy contact
- `PolicyContactUpdate` - Update policy contact
- `PolicyContactDelete` - Remove policy contact

### 5. **Claims Management**
- `ClaimGetById` - Retrieve claim by ID
- `ClaimGetListByCustomerId` - Get claims for customer
- `ClaimGetListByPolicyId` - Get claims for policy

### 6. **Employee Management**
- `EmployeeGetByCode` - Get employee by code
- `EmployeeGetByShortName` - Get employee by short name
- `EmployeeGetListAll` - Get all employees
- `EmployeeGetListByLastNamePrefix` - Search employees

### 7. **Company/Carrier Management**
- `CompanyGetByCode` - Get company by code
- `CompanyGetListAll` - Get all companies
- `CompanyGetListByCompanyNamePrefix` - Search companies

### 8. **Broker Management**
- `BrokerGetByCode` - Get broker by code
- `BrokerGetByShortName` - Get broker by short name
- `BrokerGetListAll` - Get all brokers
- `BrokerGetListByLastNamePrefix` - Search brokers

### 9. **Banking & Financial**
- `BankGetByCode` - Get bank by code
- `BankGetListAll` - Get all banks
- `BankGetListByAccountType` - Get banks by account type
- `DepositGetById` - Get deposit information
- `DepositGetListByDepositDate` - Get deposits by date

### 10. **Activities & Notes**
- `CommonActivityInsert` - Insert activities for various entities
- `CommonNoteInsert` - Insert notes for various entities
- `CommonNoteGetNoteTextById` - Get note text
- `PersonalNoteInsert` - Insert personal notes
- `PersonalNoteGetNoteTextById` - Get personal note text

### 11. **Suspense Management**
- `CommonSuspenseInsert` - Create suspense items
- `CommonSuspenseGetBySuspenseId` - Get suspense by ID
- `CommonSuspenseDelete` - Delete suspense items
- `CustomerSuspenseInsert` - Customer-specific suspense

### 12. **Vendor Management**
- `VendorGetByCode` - Get vendor by code
- `VendorGetListAll` - Get all vendors
- `VendorGetListByIsCompany` - Get vendors by company type
- `VendorInvoiceGetById` - Get vendor invoice
- `VendorInvoiceGetListByVendor` - Get invoices for vendor

### 13. **Utility Operations**
- `ValueListGet` - Get value lists (dropdowns, lookups)
- `SearchByPhoneNumber` - Search across customers, brokers, employees
- `S1099GetListAll` - Get 1099 categories and types
- `PlanTypeGetByCode` - Get plan type information

### 14. **Premium & Transaction Management**
- `PolicyTransactionPremiumGet` - Get transaction premium
- `PolicyTransactionPremiumInsert` - Insert premium transaction
- `PolicyTransactionPremiumUpdate` - Update premium transaction
- `PolicyTransactionPremiumDelete` - Delete premium transaction

## Key Features

### **Comprehensive Data Access**
- Full CRUD operations for most entities
- List and search capabilities with various filters
- Relationship management between entities

### **Business Logic Support**
- Policy lifecycle management (New, Endorse, Renew, Correct)
- Activity and suspense tracking
- Note management across all entities

### **Search Capabilities**
- Prefix-based searches for names
- Phone number searches across multiple entity types
- Date-based filtering for transactions

### **Data Integrity**
- Required field validation
- Business rule enforcement
- Transaction history preservation

## Integration Considerations

### **Authentication Flow**
1. Call `Login` method with agency credentials
2. Receive session token for subsequent calls
3. Include token in all API requests
4. Handle session expiration and re-authentication

### **Error Handling**
- SOAP fault responses for errors
- Detailed error messages and codes
- Validation error reporting

### **Performance**
- Batch operations where available
- List methods for efficient data retrieval
- Pagination support for large datasets

### **Security**
- Employee-based data security
- Business unit restrictions
- Audit trail maintenance

## Common Use Cases

1. **Customer Relationship Management**
   - Sync customer data with CRM systems
   - Manage customer communications and activities

2. **Policy Administration**
   - Policy lifecycle management
   - Premium calculations and adjustments
   - Document generation triggers

3. **Claims Processing**
   - Claims data synchronization
   - Status updates and notifications

4. **Reporting & Analytics**
   - Data extraction for business intelligence
   - Custom report generation
   - Performance metrics tracking

5. **Third-Party Integrations**
   - Carrier system synchronization
   - Financial system integration
   - Document management systems

## Technical Requirements

### **SOAP Implementation**
- XML message formatting
- SOAP envelope structure
- Namespace handling
- WS-Security for authentication

### **Data Types**
- Complex types for entity structures
- Arrays for list operations
- Date/time formatting requirements
- Null value handling

### **Connection Management**
- Session management
- Connection pooling
- Timeout handling
- Retry logic for failed requests

## Best Practices

1. **Authentication Management**
   - Cache session tokens appropriately
   - Implement automatic re-authentication
   - Handle concurrent session limits

2. **Data Synchronization**
   - Use incremental updates where possible
   - Implement conflict resolution strategies
   - Maintain data consistency checks

3. **Error Handling**
   - Implement comprehensive error logging
   - Provide meaningful error messages to users
   - Handle partial failures gracefully

4. **Performance Optimization**
   - Use list methods for bulk operations
   - Implement caching for reference data
   - Minimize API calls through efficient queries

This API provides comprehensive access to AMS360 functionality, making it suitable for building robust integrations with insurance agency management systems.