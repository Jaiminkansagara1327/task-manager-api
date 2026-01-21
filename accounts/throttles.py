from rest_framework.throttling import AnonRateThrottle, UserRateThrottle

class RegisterThrottle(AnonRateThrottle):
    """
    Throttle class for registration endpoint.
    Limits registration attempts to prevent spam accounts.
    """
    scope = 'register'


class LoginThrottle(AnonRateThrottle):
    """
    Throttle class for login endpoint.
    Limits login attempts to prevent brute force attacks.
    """
    scope = 'auth'


class BurstAnonThrottle(AnonRateThrottle):
    """
    Burst rate throttle for anonymous users.
    Prevents rapid successive requests.
    """
    scope = 'anon_burst'


class BurstUserThrottle(UserRateThrottle):
    """
    Burst rate throttle for authenticated users.
    Prevents rapid successive requests.
    """
    scope = 'user_burst'
