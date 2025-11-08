#!/usr/bin/env python3
"""
AMS360 WSAPI v3 Client Example
Demonstrates how to integrate with Vertafore AMS360 Web Service API v3

This example shows:
- Authentication with AMS360
- Customer management operations
- Policy retrieval
- Error handling
- Session management
"""

import requests
import xml.etree.ElementTree as ET
from datetime import datetime
import logging
from typing import Optional, Dict, List, Any

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AMS360Client:
    """
    AMS360 WSAPI v3 Client for interacting with Vertafore AMS360 system
    """
    
    def __init__(self, agency_no: str, login_id: str, password: str, employee_code: Optional[str] = None):
        """
        Initialize AMS360 client
        
        Args:
            agency_no: AMS360 agency number (e.g., "1000000-1")
            login_id: WSAPI user ID
            password: WSAPI password
            employee_code: Optional employee code for security
        """
        self.base_url = "https://wsapi.ams360.com/v3/WSAPIService.svc"
        self.agency_no = agency_no
        self.login_id = login_id
        self.password = password
        self.employee_code = employee_code
        self.session_token = None
        self.namespace = "https://wsapi.ams360.com/v3.0"
        
        # SOAP headers
        self.headers = {
            'Content-Type': 'text/xml; charset=utf-8',
            'SOAPAction': ''
        }
    
    def _create_soap_envelope(self, body_content: str, action: str) -> str:
        """Create SOAP envelope with proper namespaces"""
        self.headers['SOAPAction'] = f'"{self.namespace}/WSAPIServiceContract/{action}"'
        
        envelope = f'''<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" 
               xmlns:wsapi="{self.namespace}">
    <soap:Header/>
    <soap:Body>
        {body_content}
    </soap:Body>
</soap:Envelope>'''
        return envelope
    
    def _parse_soap_response(self, response_text: str) -> ET.Element:
        """Parse SOAP response and extract body content"""
        try:
            root = ET.fromstring(response_text)
            # Find the body element
            body = root.find('.//{http://schemas.xmlsoap.org/soap/envelope/}Body')
            if body is None:
                raise ValueError("No SOAP body found in response")
            return body
        except ET.ParseError as e:
            logger.error(f"Failed to parse SOAP response: {e}")
            raise
    
    def login(self) -> bool:
        """
        Authenticate with AMS360 and obtain session token
        
        Returns:
            bool: True if login successful, False otherwise
        """
        try:
            # Create login request body
            employee_code_xml = f"<wsapi:EmployeeCode>{self.employee_code}</wsapi:EmployeeCode>" if self.employee_code else ""
            
            body_content = f'''
                <wsapi:Login>
                    <wsapi:Request>
                        <wsapi:AgencyNo>{self.agency_no}</wsapi:AgencyNo>
                        <wsapi:LoginId>{self.login_id}</wsapi:LoginId>
                        <wsapi:Password>{self.password}</wsapi:Password>
                        {employee_code_xml}
                    </wsapi:Request>
                </wsapi:Login>
            '''
            
            soap_envelope = self._create_soap_envelope(body_content, "Login")
            
            response = requests.post(self.base_url, data=soap_envelope, headers=self.headers)
            response.raise_for_status()
            
            # Parse response to extract session token
            body = self._parse_soap_response(response.text)
            
            # Look for LoginResponse and extract session info
            login_response = body.find(f'.//{{{self.namespace}}}LoginResponse')
            if login_response is not None:
                result = login_response.find(f'.//{{{self.namespace}}}LoginResult')
                if result is not None:
                    # Extract session token or success indicator
                    self.session_token = "authenticated"  # Simplified for example
                    logger.info("Successfully authenticated with AMS360")
                    return True
            
            logger.error("Login failed - no valid response received")
            return False
            
        except requests.RequestException as e:
            logger.error(f"Network error during login: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error during login: {e}")
            return False
    
    def get_customer_by_id(self, customer_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve customer information by customer ID
        
        Args:
            customer_id: AMS360 customer ID
            
        Returns:
            Dict containing customer information or None if not found
        """
        if not self.session_token:
            logger.error("Not authenticated. Please login first.")
            return None
        
        try:
            body_content = f'''
                <wsapi:CustomerGet>
                    <wsapi:Request>
                        <wsapi:CustomerId>{customer_id}</wsapi:CustomerId>
                    </wsapi:Request>
                </wsapi:CustomerGet>
            '''
            
            soap_envelope = self._create_soap_envelope(body_content, "CustomerGet")
            
            response = requests.post(self.base_url, data=soap_envelope, headers=self.headers)
            response.raise_for_status()
            
            body = self._parse_soap_response(response.text)
            
            # Parse customer response
            customer_response = body.find(f'.//{{{self.namespace}}}CustomerGetResponse')
            if customer_response is not None:
                # Extract customer data (simplified parsing)
                customer_data = self._parse_customer_data(customer_response)
                return customer_data
            
            return None
            
        except requests.RequestException as e:
            logger.error(f"Network error retrieving customer: {e}")
            return None
        except Exception as e:
            logger.error(f"Error retrieving customer: {e}")
            return None
    
    def get_policies_by_customer_id(self, customer_id: str) -> List[Dict[str, Any]]:
        """
        Retrieve policies for a specific customer
        
        Args:
            customer_id: AMS360 customer ID
            
        Returns:
            List of policy dictionaries
        """
        if not self.session_token:
            logger.error("Not authenticated. Please login first.")
            return []
        
        try:
            body_content = f'''
                <wsapi:PolicyGetListByCustomerId>
                    <wsapi:Request>
                        <wsapi:CustomerId>{customer_id}</wsapi:CustomerId>
                    </wsapi:Request>
                </wsapi:PolicyGetListByCustomerId>
            '''
            
            soap_envelope = self._create_soap_envelope(body_content, "PolicyGetListByCustomerId")
            
            response = requests.post(self.base_url, data=soap_envelope, headers=self.headers)
            response.raise_for_status()
            
            body = self._parse_soap_response(response.text)
            
            # Parse policy list response
            policy_response = body.find(f'.//{{{self.namespace}}}PolicyGetListByCustomerIdResponse')
            if policy_response is not None:
                policies = self._parse_policy_list(policy_response)
                return policies
            
            return []
            
        except requests.RequestException as e:
            logger.error(f"Network error retrieving policies: {e}")
            return []
        except Exception as e:
            logger.error(f"Error retrieving policies: {e}")
            return []
    
    def search_customers_by_last_name(self, last_name_prefix: str) -> List[Dict[str, Any]]:
        """
        Search customers by last name prefix
        
        Args:
            last_name_prefix: Beginning of last name to search for
            
        Returns:
            List of customer dictionaries
        """
        if not self.session_token:
            logger.error("Not authenticated. Please login first.")
            return []
        
        try:
            body_content = f'''
                <wsapi:CustomerGetListByLastNamePrefix>
                    <wsapi:Request>
                        <wsapi:LastNamePrefix>{last_name_prefix}</wsapi:LastNamePrefix>
                    </wsapi:Request>
                </wsapi:CustomerGetListByLastNamePrefix>
            '''
            
            soap_envelope = self._create_soap_envelope(body_content, "CustomerGetListByLastNamePrefix")
            
            response = requests.post(self.base_url, data=soap_envelope, headers=self.headers)
            response.raise_for_status()
            
            body = self._parse_soap_response(response.text)
            
            # Parse customer list response
            customer_response = body.find(f'.//{{{self.namespace}}}CustomerGetListByLastNamePrefixResponse')
            if customer_response is not None:
                customers = self._parse_customer_list(customer_response)
                return customers
            
            return []
            
        except requests.RequestException as e:
            logger.error(f"Network error searching customers: {e}")
            return []
        except Exception as e:
            logger.error(f"Error searching customers: {e}")
            return []
    
    def insert_customer_activity(self, customer_id: str, activity_code: str, description: str) -> bool:
        """
        Insert an activity for a customer
        
        Args:
            customer_id: AMS360 customer ID
            activity_code: Activity type code
            description: Activity description
            
        Returns:
            bool: True if successful, False otherwise
        """
        if not self.session_token:
            logger.error("Not authenticated. Please login first.")
            return False
        
        try:
            current_date = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
            
            body_content = f'''
                <wsapi:CustomerActivityInsert>
                    <wsapi:Request>
                        <wsapi:CustomerId>{customer_id}</wsapi:CustomerId>
                        <wsapi:ActivityCode>{activity_code}</wsapi:ActivityCode>
                        <wsapi:Description>{description}</wsapi:Description>
                        <wsapi:ActivityDate>{current_date}</wsapi:ActivityDate>
                    </wsapi:Request>
                </wsapi:CustomerActivityInsert>
            '''
            
            soap_envelope = self._create_soap_envelope(body_content, "CustomerActivityInsert")
            
            response = requests.post(self.base_url, data=soap_envelope, headers=self.headers)
            response.raise_for_status()
            
            body = self._parse_soap_response(response.text)
            
            # Check for successful response
            activity_response = body.find(f'.//{{{self.namespace}}}CustomerActivityInsertResponse')
            if activity_response is not None:
                logger.info(f"Successfully inserted activity for customer {customer_id}")
                return True
            
            return False
            
        except requests.RequestException as e:
            logger.error(f"Network error inserting activity: {e}")
            return False
        except Exception as e:
            logger.error(f"Error inserting activity: {e}")
            return False
    
    def _parse_customer_data(self, customer_element: ET.Element) -> Dict[str, Any]:
        """Parse customer data from XML response"""
        # Simplified parsing - in real implementation, parse all customer fields
        customer_data = {
            'customer_id': self._get_element_text(customer_element, 'CustomerId'),
            'customer_number': self._get_element_text(customer_element, 'CustomerNumber'),
            'first_name': self._get_element_text(customer_element, 'FirstName'),
            'last_name': self._get_element_text(customer_element, 'LastName'),
            'company_name': self._get_element_text(customer_element, 'CompanyName'),
            'phone': self._get_element_text(customer_element, 'Phone'),
            'email': self._get_element_text(customer_element, 'Email')
        }
        return customer_data
    
    def _parse_customer_list(self, response_element: ET.Element) -> List[Dict[str, Any]]:
        """Parse list of customers from XML response"""
        customers = []
        # Find all customer elements in the response
        customer_elements = response_element.findall(f'.//{{{self.namespace}}}Customer')
        for customer_elem in customer_elements:
            customer_data = self._parse_customer_data(customer_elem)
            customers.append(customer_data)
        return customers
    
    def _parse_policy_list(self, response_element: ET.Element) -> List[Dict[str, Any]]:
        """Parse list of policies from XML response"""
        policies = []
        # Find all policy elements in the response
        policy_elements = response_element.findall(f'.//{{{self.namespace}}}Policy')
        for policy_elem in policy_elements:
            policy_data = {
                'policy_id': self._get_element_text(policy_elem, 'PolicyId'),
                'policy_number': self._get_element_text(policy_elem, 'PolicyNumber'),
                'effective_date': self._get_element_text(policy_elem, 'EffectiveDate'),
                'expiration_date': self._get_element_text(policy_elem, 'ExpirationDate'),
                'premium': self._get_element_text(policy_elem, 'Premium'),
                'status': self._get_element_text(policy_elem, 'Status')
            }
            policies.append(policy_data)
        return policies
    
    def _get_element_text(self, parent: ET.Element, tag_name: str) -> Optional[str]:
        """Safely extract text from XML element"""
        element = parent.find(f'.//{{{self.namespace}}}{tag_name}')
        return element.text if element is not None else None


def main():
    """
    Example usage of AMS360Client
    """
    # Initialize client with your credentials
    client = AMS360Client(
        agency_no="YOUR_AGENCY_NUMBER",  # e.g., "1000000-1"
        login_id="YOUR_LOGIN_ID",
        password="YOUR_PASSWORD",
        employee_code="YOUR_EMPLOYEE_CODE"  # Optional
    )
    
    # Authenticate
    if not client.login():
        print("Failed to authenticate with AMS360")
        return
    
    print("Successfully authenticated with AMS360!")
    
    # Example operations
    try:
        # Search for customers
        print("\n--- Searching for customers with last name starting with 'Smith' ---")
        customers = client.search_customers_by_last_name("Smith")
        for customer in customers[:5]:  # Show first 5 results
            print(f"Customer: {customer['first_name']} {customer['last_name']} - ID: {customer['customer_id']}")
        
        if customers:
            # Get detailed info for first customer
            customer_id = customers[0]['customer_id']
            print(f"\n--- Getting detailed info for customer {customer_id} ---")
            customer_detail = client.get_customer_by_id(customer_id)
            if customer_detail:
                print(f"Customer Details: {customer_detail}")
            
            # Get policies for this customer
            print(f"\n--- Getting policies for customer {customer_id} ---")
            policies = client.get_policies_by_customer_id(customer_id)
            for policy in policies:
                print(f"Policy: {policy['policy_number']} - Premium: {policy['premium']}")
            
            # Insert an activity
            print(f"\n--- Inserting activity for customer {customer_id} ---")
            success = client.insert_customer_activity(
                customer_id=customer_id,
                activity_code="CALL",
                description="API integration test call"
            )
            print(f"Activity insertion {'successful' if success else 'failed'}")
    
    except Exception as e:
        print(f"Error during operations: {e}")


if __name__ == "__main__":
    main()