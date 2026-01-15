from fastapi import FastAPI, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from passlib.context import CryptContext
import secrets
import os
from typing import Optional

# Security configuration
class SecurityConfig:
    # Secret key for JWT tokens (should be set in environment)
    SECRET_KEY = os.getenv("SECRET_KEY", secrets.token_urlsafe(32))
    
    # Algorithm for JWT encoding
    ALGORITHM = "HS256"
    
    # Access token expiration time in minutes
    ACCESS_TOKEN_EXPIRE_MINUTES = 30
    
    # Password hashing context
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    
    # Security headers
    security_headers = {
        "X-Content-Type-Options": "nosniff",
        "X-Frame-Options": "DENY",
        "X-XSS-Protection": "1; mode=block",
        "Strict-Transport-Security": "max-age=31536000; includeSubDomains"
    }

# Initialize security components
security = HTTPBearer()
security_config = SecurityConfig()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password"""
    return security_config.pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Generate a hash for a plain password"""
    return security_config.pwd_context.hash(password)

def validate_api_key(credentials: HTTPAuthorizationCredentials = None) -> bool:
    """Validate API key from Authorization header"""
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No authorization header provided",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # In a real implementation, you would validate against a database of API keys
    # For this example, we'll just check if it matches an environment variable
    expected_api_key = os.getenv("API_KEY")
    if not expected_api_key or credentials.credentials != expected_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return True

def add_security_headers(app: FastAPI):
    """Add security headers to the FastAPI application"""
    # Add security headers as middleware
    @app.middleware("http")
    async def add_security_headers_middleware(request, call_next):
        response = await call_next(request)
        for header, value in security_config.security_headers.items():
            response.headers[header] = value
        return response

# Rate limiting would typically be implemented with a library like slowapi
# For this example, we'll just outline the approach:

"""
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)

def setup_rate_limiting(app: FastAPI):
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
    
    # Apply rate limiting to specific routes
    # @limiter.limit("10/minute")
    # def some_route():
    #     pass
"""