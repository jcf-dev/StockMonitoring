import secrets


def generate_secret_key():
    """
    Generates a Random Secure Secret Key for Django Settings
    """
    length = 50
    chars = (
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*(-_=+)"
    )
    secret_key = "".join(secrets.choice(chars) for i in range(length))
    return secret_key


if __name__ == "__main__":
    print(generate_secret_key())
