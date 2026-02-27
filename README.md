# Solana Transfer Skill

Transfer SOL tokens on the Solana blockchain with balance checking and transaction tracking.

## Quick Start

```bash
# Check balance
python scripts/transfer_sol.py --check-balance <ADDRESS> --network devnet

# Transfer SOL
python scripts/transfer_sol.py \
  --to <RECIPIENT_ADDRESS> \
  --amount 0.1 \
  --network devnet \
  --key-file ~/.config/solana/id.json
```

## Installation

```bash
pip install solana solders
```

## Usage

### Check Balance

```bash
python scripts/transfer_sol.py \
  --check-balance 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU \
  --network mainnet
```

### Transfer SOL

Using keypair file:
```bash
python scripts/transfer_sol.py \
  --to 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU \
  --amount 0.5 \
  --network devnet \
  --key-file ~/.config/solana/id.json
```

Using base58 private key:
```bash
python scripts/transfer_sol.py \
  --to 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU \
  --amount 0.5 \
  --network devnet \
  --private-key <BASE58_PRIVATE_KEY>
```

## Networks

- `mainnet` - Solana mainnet (real SOL)
- `devnet` - Development network (test SOL from faucet)
- `testnet` - Test network

Get devnet SOL from: https://faucet.solana.com

## Features

- Balance checking for any Solana address
- SOL transfers with automatic fee calculation
- Address validation
- Transaction confirmation tracking
- Explorer links for transaction verification
- Support for mainnet, devnet, and testnet

## Security Notes

- Never share your private key or keypair file
- Always test on devnet before using mainnet
- The script validates addresses and checks balances before sending
- Transaction fees (~0.000005 SOL) are automatically accounted for

## Transaction Fees

Solana transactions typically cost around 0.000005 SOL. The script automatically checks that you have sufficient balance to cover both the transfer amount and the fee.

## Output Example

```
✓ Connected to Solana devnet

Transfer Details:
  From: 9xQeWvG816bUx9EPjHmaT23yvVM2ZWbrrpZb9PusVFin
  To: 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU
  Amount: 0.1 SOL
  Network: devnet
  Sender balance: 1.500000000 SOL

⏳ Sending transaction...
✓ Transaction sent successfully!

Transaction Signature:
  5wHu1qwD7q5ifaN5nwdcDqNFo53GJqa7nLp2BeeEpcnrzV4FgKmmjueJL7NZ9yrBzEKRXdUuBrRWnesHc7txXCod

View on Explorer:
  https://explorer.solana.com/tx/5wHu1qwD7q5ifaN5nwdcDqNFo53GJqa7nLp2BeeEpcnrzV4FgKmmjueJL7NZ9yrBzEKRXdUuBrRWnesHc7txXCod?cluster=devnet

⏳ Waiting for confirmation...

Updated Balances:
  Sender: 1.399995000 SOL
  Recipient: 0.100000000 SOL
```

## Error Handling

The script handles common errors:
- Invalid addresses
- Insufficient balance
- Network connection issues
- Invalid keypair files
- Transaction failures

## For More Information

See `SKILL.md` for detailed implementation patterns, security best practices, and advanced usage examples.
