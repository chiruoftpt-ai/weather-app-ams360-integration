#!/usr/bin/env python3
"""
AMS360 Configuration Example
Shows different ways to configure AMS360 API credentials and settings
"""

import os
from typing import Dict, Any
from dataclasses import dataclass

@dataclass
class AMS360Config:
    """Configuration class for AMS360 API settings"""
    agency_no: str
    login_id: str
    password: str
    employee_code: str = None
    base_url: str = "https://wsapi.ams360.com/v3/WSAPIService.svc"
    timeout: int = 30
    retry_attempts: int = 3
    
    @classmethod
    def from_environment(cls) -> 'AMS360Config':
        """Load configuration from environment variables"""
        return cls(
            agency_no=os.getenv('AMS360_AGENCY_NO'),
            login_id=os.getenv('AMS360_LOGIN_ID'),
            password=os.getenv('AMS360_PASSWORD'),
            employee_code=os.getenv('AMS360_EMPLOYEE_CODE'),
            base_url=os.getenv('AMS360_BASE_URL', cls.base_url),
            timeout=int(os.getenv('AMS360_TIMEOUT', '30')),
            retry_attempts=int(os.getenv('AMS360_RETRY_ATTEMPTS', '3'))
        )
    
    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> 'AMS360Config':
        """Load configuration from dictionary"""
        return cls(**config_dict)
    
    def validate(self) -> bool:
        """Validate that required configuration is present"""
        required_fields = ['agency_no', 'login_id', 'password']
        for field in required_fields:
            if not getattr(self, field):
                raise ValueError(f"Missing required configuration: {field}")
        return True

# Example configuration dictionaries for different environments

DEVELOPMENT_CONFIG = {
    'agency_no': 'DEV-AGENCY-001',
    'login_id': 'dev_api_user',
    'password': 'dev_password',
    'employee_code': 'DEV001',
    'timeout': 60,
    'retry_attempts': 5
}

PRODUCTION_CONFIG = {
    'agency_no': 'PROD-AGENCY-001',
    'login_id': 'prod_api_user',
    'password': 'secure_prod_password',
    'employee_code': 'PROD001',
    'timeout': 30,
    'retry_attempts': 3
}

# Example usage patterns

def get_config_from_env():
    """Example: Load configuration from environment variables"""
    try:
        config = AMS360Config.from_environment()
        config.validate()
        return config
    except ValueError as e:
        print(f"Configuration error: {e}")
        return None

def get_config_for_environment(env: str):
    """Example: Load configuration based on environment"""
    configs = {
        'development': DEVELOPMENT_CONFIG,
        'production': PRODUCTION_CONFIG
    }
    
    if env not in configs:
        raise ValueError(f"Unknown environment: {env}")
    
    config = AMS360Config.from_dict(configs[env])
    config.validate()
    return config

# Environment variable template for .env file
ENV_TEMPLATE = """
# AMS360 API Configuration
AMS360_AGENCY_NO=your_agency_number_here
AMS360_LOGIN_ID=your_login_id_here
AMS360_PASSWORD=your_password_here
AMS360_EMPLOYEE_CODE=your_employee_code_here

# Optional settings
AMS360_BASE_URL=https://wsapi.ams360.com/v3/WSAPIService.svc
AMS360_TIMEOUT=30
AMS360_RETRY_ATTEMPTS=3
"""

if __name__ == "__main__":
    print("AMS360 Configuration Examples")
    print("=" * 40)
    
    # Example 1: Environment-based configuration
    print("\n1. Environment Variable Template:")
    print(ENV_TEMPLATE)
    
    # Example 2: Dictionary-based configuration
    print("\n2. Development Configuration Example:")
    dev_config = AMS360Config.from_dict(DEVELOPMENT_CONFIG)
    print(f"Agency: {dev_config.agency_no}")
    print(f"Login ID: {dev_config.login_id}")
    print(f"Timeout: {dev_config.timeout}s")
    
    # Example 3: Validation
    print("\n3. Configuration Validation:")
    try:
        dev_config.validate()
        print("✓ Configuration is valid")
    except ValueError as e:
        print(f"✗ Configuration error: {e}")