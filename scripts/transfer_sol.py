#!/usr/bin/env python3
"""
Solana SOL Transfer Script

This script provides a simple interface for transferring SOL tokens
on the Solana blockchain.

Usage:
    python transfer_sol.py --to <recipient_address> --amount <amount> --network <network>
"""

import argparse
import sys
from solana.rpc.api import Client
from solders.keypair import Keypair
from solders.pubkey import Pubkey
from solders.system_program import TransferParams, transfer
from solders.transaction import Transaction


class SolanaTransfer:
    """Handle Solana SOL transfers"""
    
    NETWORKS = {
        "mainnet": "https://api.mainnet-beta.solana.com",
        "devnet": "https://api.devnet.solana.com",
        "testnet": "https://api.testnet.solana.com"
    }
    
    def __init__(self, network="devnet"):
        """Initialize with network selection"""
        if network not in self.NETWORKS:
            raise ValueError(f"Invalid network. Choose from: {list(self.NETWORKS.keys())}")
        
        self.network = network
        self.client = Client(self.NETWORKS[network])
        print(f"✓ Connected to Solana {network}")
    
    def get_balance(self, address):
        """Get SOL balance for an address"""
        try:
            pubkey = Pubkey.from_string(address)
            balance_lamports = self.client.get_balance(pubkey).value
            balance_sol = balance_lamports / 1e9
            return balance_sol
        except Exception as e:
            print(f"✗ Error getting balance: {e}")
            return None
    
    def validate_address(self, address):
        """Validate Solana address format"""
        try:
            Pubkey.from_string(address)
            return True
        except Exception:
            return False
    
    def transfer(self, from_keypair, to_address, amount_sol):
        """
        Transfer SOL from one address to another
        
        Args:
            from_keypair: Keypair object for sender
            to_address: Recipient's public address (string)
            amount_sol: Amount in SOL (float)
        
        Returns:
            Transaction signature (string) or None if failed
        """
        
        # Validate recipient address
        if not self.validate_address(to_address):
            print(f"✗ Invalid recipient address: {to_address}")
            return None
        
        # Check sender balance
        sender_address = str(from_keypair.pubkey())
        sender_balance = self.get_balance(sender_address)
        
        if sender_balance is None:
            print("✗ Could not retrieve sender balance")
            return None
        
        # Account for transaction fee (approximately 0.000005 SOL)
        required_balance = amount_sol + 0.000005
        
        if sender_balance < required_balance:
            print(f"✗ Insufficient balance!")
            print(f"  Current balance: {sender_balance:.9f} SOL")
            print(f"  Required: {required_balance:.9f} SOL (including ~0.000005 SOL fee)")
            return None
        
        print(f"\nTransfer Details:")
        print(f"  From: {sender_address}")
        print(f"  To: {to_address}")
        print(f"  Amount: {amount_sol} SOL")
        print(f"  Network: {self.network}")
        print(f"  Sender balance: {sender_balance:.9f} SOL")
        
        # Convert SOL to lamports
        lamports = int(amount_sol * 1e9)
        
        try:
            # Create transfer instruction
            transfer_ix = transfer(
                TransferParams(
                    from_pubkey=from_keypair.pubkey(),
                    to_pubkey=Pubkey.from_string(to_address),
                    lamports=lamports
                )
            )
            
            # Get recent blockhash
            recent_blockhash = self.client.get_latest_blockhash().value.blockhash
            
            # Create transaction
            transaction = Transaction.new_with_payer(
                [transfer_ix],
                from_keypair.pubkey()
            )
            
            # Sign transaction
            transaction.sign([from_keypair], recent_blockhash)
            
            # Send transaction
            print("\n⏳ Sending transaction...")
            result = self.client.send_transaction(transaction)
            signature = str(result.value)
            
            print(f"✓ Transaction sent successfully!")
            print(f"\nTransaction Signature:")
            print(f"  {signature}")
            
            # Provide explorer link
            cluster_param = "" if self.network == "mainnet" else f"?cluster={self.network}"
            explorer_url = f"https://explorer.solana.com/tx/{signature}{cluster_param}"
            print(f"\nView on Explorer:")
            print(f"  {explorer_url}")
            
            # Show updated balances
            print(f"\n⏳ Waiting for confirmation...")
            import time
            time.sleep(2)  # Wait a bit for balance to update
            
            new_sender_balance = self.get_balance(sender_address)
            new_recipient_balance = self.get_balance(to_address)
            
            if new_sender_balance is not None and new_recipient_balance is not None:
                print(f"\nUpdated Balances:")
                print(f"  Sender: {new_sender_balance:.9f} SOL")
                print(f"  Recipient: {new_recipient_balance:.9f} SOL")
            
            return signature
            
        except Exception as e:
            print(f"\n✗ Transaction failed: {e}")
            return None


def load_keypair_from_file(filepath):
    """Load keypair from JSON file"""
    import json
    try:
        with open(filepath, 'r') as f:
            secret_key = json.load(f)
        return Keypair.from_bytes(bytes(secret_key))
    except Exception as e:
        print(f"✗ Error loading keypair from file: {e}")
        return None


def load_keypair_from_base58(base58_string):
    """Load keypair from base58 private key string"""
    try:
        return Keypair.from_base58_string(base58_string)
    except Exception as e:
        print(f"✗ Error loading keypair from base58: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(
        description="Transfer SOL on Solana blockchain",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Transfer 0.1 SOL on devnet
  python transfer_sol.py --to 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU --amount 0.1 --network devnet --key-file ~/.config/solana/id.json
  
  # Check balance
  python transfer_sol.py --check-balance 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU --network mainnet
        """
    )
    
    parser.add_argument('--to', type=str, help='Recipient address')
    parser.add_argument('--amount', type=float, help='Amount of SOL to transfer')
    parser.add_argument('--network', type=str, default='devnet', 
                       choices=['mainnet', 'devnet', 'testnet'],
                       help='Solana network (default: devnet)')
    parser.add_argument('--key-file', type=str, help='Path to sender keypair JSON file')
    parser.add_argument('--private-key', type=str, help='Sender private key (base58)')
    parser.add_argument('--check-balance', type=str, help='Check balance of an address')
    
    args = parser.parse_args()
    
    # Initialize transfer handler
    try:
        transfer_handler = SolanaTransfer(network=args.network)
    except Exception as e:
        print(f"✗ Failed to initialize: {e}")
        sys.exit(1)
    
    # Check balance mode
    if args.check_balance:
        balance = transfer_handler.get_balance(args.check_balance)
        if balance is not None:
            print(f"\nBalance: {balance:.9f} SOL")
            print(f"Address: {args.check_balance}")
            print(f"Network: {args.network}")
        sys.exit(0 if balance is not None else 1)
    
    # Transfer mode - validate required arguments
    if not args.to or not args.amount:
        print("✗ Error: --to and --amount are required for transfers")
        parser.print_help()
        sys.exit(1)
    
    if not args.key_file and not args.private_key:
        print("✗ Error: Either --key-file or --private-key is required")
        parser.print_help()
        sys.exit(1)
    
    # Load sender keypair
    if args.key_file:
        sender_keypair = load_keypair_from_file(args.key_file)
    else:
        sender_keypair = load_keypair_from_base58(args.private_key)
    
    if sender_keypair is None:
        print("✗ Failed to load sender keypair")
        sys.exit(1)
    
    # Perform transfer
    signature = transfer_handler.transfer(
        from_keypair=sender_keypair,
        to_address=args.to,
        amount_sol=args.amount
    )
    
    sys.exit(0 if signature else 1)


if __name__ == "__main__":
    main()
