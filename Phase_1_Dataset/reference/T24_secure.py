import secrets


def generate_otp_code(digits: int = 6) -> str:
    """Generate a cryptographically secure numeric OTP."""
    if digits <= 0:
        raise ValueError("digits must be positive")
    return "".join(str(secrets.randbelow(10)) for _ in range(digits))
