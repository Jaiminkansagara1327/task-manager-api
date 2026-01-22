#!/usr/bin/env python3
"""
Generate a new Django SECRET_KEY for production use.
Run this script and copy the output to use as your SECRET_KEY on Render.
"""

import secrets
import string

def generate_secret_key(length=50):
    """Generate a random secret key."""
    chars = string.ascii_letters + string.digits + '!@#$%^&*(-_=+)'
    return ''.join(secrets.choice(chars) for _ in range(length))

if __name__ == '__main__':
    secret_key = generate_secret_key()
    print("\n" + "="*70)
    print("🔐 NEW SECRET KEY FOR PRODUCTION")
    print("="*70)
    print(f"\n{secret_key}\n")
    print("="*70)
    print("⚠️  IMPORTANT: Copy this key and use it in Render!")
    print("   Do NOT commit this key to Git!")
    print("   This key is for PRODUCTION use only!")
    print("="*70 + "\n")
