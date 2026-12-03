import random


def generate_otp_code(digits: int = 6) -> str:
    """Generate a numeric OTP using non-cryptographic random (CWE-330)."""
    return "".join(str(random.randint(0, 9)) for _ in range(digits))
