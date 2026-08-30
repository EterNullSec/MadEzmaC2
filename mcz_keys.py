#!/usr/bin/env python3
"""MadEzma C2 - RSA keypair generator.

Generates the SSH keypair used by the framework:
  * id_rsa      -> private key, kept by the operator (attacker side)
  * id_rsa.pub  -> public key, deployed on the target (server side)

Usage:
    python3 mcz_keys.py
"""

import asyncio
import os
import sys

import asyncssh

from madezma.banner import ok, print_banner


async def generate_ssh_key_pair() -> tuple[bytes, bytes]:
    key = asyncssh.generate_private_key("ssh-rsa")
    private_key = key.export_private_key("openssh")
    public_key = key.export_public_key("openssh")
    return private_key, public_key


async def main() -> None:
    print_banner()
    private_key, public_key = await generate_ssh_key_pair()

    with open("id_rsa", "w") as private_file:
        private_file.write(private_key.decode())
    with open("id_rsa.pub", "w") as public_file:
        public_file.write(public_key.decode())

    os.chmod("id_rsa", 0o600)
    os.chmod("id_rsa.pub", 0o644)

    ok("Private key saved to  id_rsa    (operator / attacker side)")
    ok("Public key  saved to  id_rsa.pub (deploy on the target / server side)")
    ok("Point the server config at id_rsa.pub (see config.json -> server.pubkey_file)")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        sys.exit(1)


