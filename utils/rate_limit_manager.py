# rate_limit_manager.py
"""
Simplified rate limit manager - removes internal tracking and relies on scheduler.
All rate limiting is now handled by the scheduler's job frequency and timing.
"""
import logging

# Initialize logger at module level
logger = logging.getLogger(__name__)

def is_rate_limited():
    """
    Always return False - scheduler handles all rate limiting.
    This prevents false positives while maintaining API compatibility.
    """
    return False

def update_rate_limit_state_from_headers(headers):
    """
    No-op function that maintains API compatibility.
    Optionally logs API header info for debugging purposes.
    """
    if 'x-app-limit-24hour-remaining' in headers:
        remaining = int(headers['x-app-limit-24hour-remaining'])
        reset_timestamp = int(headers['x-app-limit-24hour-reset'])
        logger.info(f"📊 API headers (informational): {remaining} posts remaining, resets at {reset_timestamp}")

def decrement_rate_limit_counter():
    """
    No-op function that maintains API compatibility.
    Counter tracking is no longer needed since scheduler handles limits.
    """
    pass