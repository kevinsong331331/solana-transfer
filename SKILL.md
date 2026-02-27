---
name: solana-transfer
description: Transfer SOL tokens between Solana addresses. Use this skill when users want to send SOL, transfer Solana tokens, check wallet balance, or perform any Solana blockchain transactions. Trigger when users mention Solana, SOL transfers, wallet operations, or blockchain transactions on Solana network.
---

# Solana Transfer Skill

This skill helps you transfer SOL tokens on the Solana blockchain, check wallet balances, and manage Solana transactions.

## When to Use This Skill

Use this skill whenever the user wants to:
- Transfer SOL from one address to another
- Check SOL balance of a wallet
- Verify transaction status on Solana
- Work with Solana mainnet, devnet, or testnet
- Get transaction history for a Solana address

## Core Capabilities

### 1. Transfer SOL

Transfer SOL tokens from one wallet to another with proper authorization.

**Required Information:**
- Sender's private key or keypair (for authorization)
- Recipient's public address
- Amount of SOL to transfer
- Network selection (mainnet-beta, devnet, testnet)

**Process:**
1. Validate the recipient address format
2. Check sender's balance to ensure sufficient funds
3. Create and sign the transaction
4. Submit to the Solana network
5. Confirm transaction and return transaction signature

### 2. Check Balance

Query the SOL balance of any Solana address.

**Required Information:**
- Wallet public address
- Network selection

### 3. Transaction Verification

Verify and track transaction status using transaction signature.

**Required Information:**
- Transaction signature
- Network selection

## Implementation Guide

### Setup Requirements

Install the required Python library:
```bash
pip install solana solders
```

Or for Node.js:
```bash
npm install @solana/web3.js
```

### Python Implementation Pattern

Use the `solana` Python library for blockchain interactions:

```python
from solana.rpc.api import Client
from solana.transaction import Transaction
from solders.keypair import Keypair
from solders.pubkey import Pubkey
from solders.system_program import TransferParams, transfer
from solders.transaction import Transaction as SoldersTransaction

# Connect to network
def get_client(network="devnet"):
    networks = {
        "mainnet": "https://api.mainnet-beta.solana.com",
        "devnet": "https://api.devnet.solana.com",
        "testnet": "https://api.testnet.solana.com"
    }
    return Client(networks.get(network, networks["devnet"]))

# Check balance
def check_balance(address, network="devnet"):
    client = get_client(network)
    pubkey = Pubkey.from_string(address)
    balance = client.get_balance(pubkey)
    return balance.value / 1e9  # Convert lamports to SOL

# Transfer SOL
def transfer_sol(from_keypair, to_address, amount_sol, network="devnet"):
    client = get_client(network)
    
    # Convert SOL to lamports (1 SOL = 1e9 lamports)
    lamports = int(amount_sol * 1e9)
    
    # Create transfer instruction
    transfer_ix = transfer(
        TransferParams(
            from_pubkey=from_keypair.pubkey(),
            to_pubkey=Pubkey.from_string(to_address),
            lamports=lamports
        )
    )
    
    # Get recent blockhash
    recent_blockhash = client.get_latest_blockhash().value.blockhash
    
    # Create and sign transaction
    transaction = SoldersTransaction.new_with_payer(
        [transfer_ix],
        from_keypair.pubkey()
    )
    transaction.sign([from_keypair], recent_blockhash)
    
    # Send transaction
    result = client.send_transaction(transaction)
    return result.value
```

### JavaScript/TypeScript Implementation Pattern

```javascript
const { Connection, Keypair, PublicKey, Transaction, SystemProgram, LAMPORTS_PER_SOL } = require('@solana/web3.js');

// Connect to network
function getConnection(network = 'devnet') {
  const networks = {
    mainnet: 'https://api.mainnet-beta.solana.com',
    devnet: 'https://api.devnet.solana.com',
    testnet: 'https://api.testnet.solana.com'
  };
  return new Connection(networks[network] || networks.devnet);
}

// Check balance
async function checkBalance(address, network = 'devnet') {
  const connection = getConnection(network);
  const publicKey = new PublicKey(address);
  const balance = await connection.getBalance(publicKey);
  return balance / LAMPORTS_PER_SOL;
}

// Transfer SOL
async function transferSOL(fromKeypair, toAddress, amountSOL, network = 'devnet') {
  const connection = getConnection(network);
  
  const transaction = new Transaction().add(
    SystemProgram.transfer({
      fromPubkey: fromKeypair.publicKey,
      toPubkey: new PublicKey(toAddress),
      lamports: amountSOL * LAMPORTS_PER_SOL
    })
  );
  
  const signature = await connection.sendTransaction(transaction, [fromKeypair]);
  await connection.confirmTransaction(signature);
  
  return signature;
}
```

## Security Best Practices

**CRITICAL SECURITY GUIDELINES:**

1. **Never log or display private keys**: Private keys and keypairs must be handled with extreme care. Never print them to console or include them in error messages.

2. **Validate addresses**: Always validate recipient addresses before sending transactions to prevent loss of funds.

3. **Check balances first**: Before attempting a transfer, verify the sender has sufficient balance including transaction fees.

4. **Use appropriate networks**: 
   - Use devnet or testnet for testing
   - Only use mainnet for production with real funds
   - Make the network selection explicit and clear to the user

5. **Confirm transactions**: Always wait for transaction confirmation and provide the transaction signature to the user for verification.

6. **Handle errors gracefully**: Provide clear error messages for common issues:
   - Insufficient balance
   - Invalid address format
   - Network connectivity issues
   - Transaction failures

## User Interaction Pattern

When a user requests a transfer, follow this flow:

1. **Gather information**:
   - Ask for recipient address
   - Ask for amount to transfer
   - Confirm network (default to devnet for safety)
   - Request authorization method (private key or keypair file)

2. **Validate inputs**:
   - Verify recipient address is valid Solana address
   - Check amount is positive and reasonable
   - Verify sender has sufficient balance

3. **Execute transfer**:
   - Create the transaction
   - Sign with sender's keypair
   - Submit to network
   - Wait for confirmation

4. **Report results**:
   - Provide transaction signature
   - Show transaction explorer link
   - Confirm final balances

## Example Interactions

**Example 1: Simple Transfer**
```
User: "Transfer 0.5 SOL to 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU"


Response:
- Confirm recipient address
- Ask for sender's keypair/private key
- Confirm network (suggest devnet for testing)
- Check sender balance
- Execute transfer
- Return transaction signature and explorer link
```

**Example 2: Check Balance**
```
User: "What's the balance of my Solana wallet 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU?"

Response:
- Ask which network (mainnet/devnet/testnet)
- Query balance
- Display balance in SOL
```

**Example 3: Verify Transaction**
```
User: "Check if this transaction went through: 5wHu1qwD7q5ifaN5nwdcDqNFo53GJqa7nLp2BeeEpcnrzV4FgKmmjueJL7NZ9yrBzEKRXdUuBrRWnesHc7txXCod"

Response:
- Ask which network
- Query transaction status
- Display confirmation status, block info, and transaction details
```

## Common Pitfalls to Avoid

1. **Mixing networks**: Don't use a mainnet address on devnet or vice versa. Always confirm the network with the user.

2. **Insufficient fees**: Solana transactions require a small fee (typically 0.000005 SOL). Ensure the sender has slightly more than the transfer amount.

3. **Not waiting for confirmation**: Always wait for transaction confirmation before reporting success.

4. **Hardcoding RPC endpoints**: Use reliable RPC endpoints or allow users to specify custom ones for better reliability.

## Transaction Fees

Solana transactions typically cost around 0.000005 SOL (5,000 lamports). Always account for this when checking if a wallet has sufficient balance.

## Network Endpoints

**Official Endpoints:**
- Mainnet: `https://api.mainnet-beta.solana.com`
- Devnet: `https://api.devnet.solana.com`
- Testnet: `https://api.testnet.solana.com`

**Alternative RPC Providers** (for better reliability):
- QuickNode
- Alchemy
- Helius
- Triton

## Transaction Explorers

Provide users with explorer links to verify their transactions:
- Mainnet: `https://explorer.solana.com/tx/{signature}`
- Devnet: `https://explorer.solana.com/tx/{signature}?cluster=devnet`
- Testnet: `https://explorer.solana.com/tx/{signature}?cluster=testnet`

Alternative explorers:
- Solscan: `https://solscan.io/tx/{signature}`
- Solana Beach: `https://solanabeach.io/transaction/{signature}`

## Error Handling

Provide clear, actionable error messages:

- **"Insufficient funds"**: "The sender wallet has X SOL but needs Y SOL (including ~0.000005 SOL for fees)"
- **"Invalid address"**: "The recipient address is not a valid Solana address. Please check and try again."
- **"Network error"**: "Unable to connect to Solana network. Please check your internet connection or try a different RPC endpoint."
- **"Transaction failed"**: "Transaction was submitted but failed. Signature: {sig}. Check the explorer for details."

## Advanced Features

### SPL Token Transfers

For transferring SPL tokens (not just SOL), you'll need additional libraries:

```bash
pip install spl-token
```

The process is similar but requires:
- Token mint address
- Associated token accounts for sender and recipient
- Token program instructions

### Batch Transfers

For sending to multiple recipients, create a transaction with multiple transfer instructions to save on fees.

### Priority Fees

During network congestion, you may want to add priority fees to ensure faster transaction processing.

## Testing Recommendations

1. **Always test on devnet first**: Never test with real funds on mainnet
2. **Use faucets**: Get free devnet SOL from https://faucet.solana.com
3. **Verify with explorer**: Always check transactions on Solana Explorer
4. **Test error cases**: Try invalid addresses, insufficient balances, etc.

## Output Format

When completing a transfer, provide:

```
✓ Transfer successful!

Transaction Details:
- From: {sender_address}
- To: {recipient_address}
- Amount: {amount} SOL
- Network: {network}
- Transaction Signature: {signature}
- Explorer: {explorer_link}

Balances:
- Sender new balance: {sender_balance} SOL
- Recipient new balance: {recipient_balance} SOL
```

## Script Template

When creating a transfer script for the user, use this structure:

```python
#!/usr/bin/env python3
"""
Solana SOL Transfer Script
"""

from solana.rpc.api import Client
from solders.keypair import Keypair
from solders.pubkey import Pubkey
from solders.system_program import TransferParams, transfer
from solders.transaction import Transaction
import sys

def main():
    # Configuration
    NETWORK = "devnet"  # Change to "mainnet" for production
    RECIPIENT = "RECIPIENT_ADDRESS_HERE"
    AMOUNT_SOL = 0.1
    
    # Load sender keypair (implement secure key loading)
    # sender_keypair = Keypair.from_base58_string("YOUR_PRIVATE_KEY")
    
    # Connect to network
    client = Client(f"https://api.{NETWORK}.solana.com")
    
    # Check balance
    balance = client.get_balance(sender_keypair.pubkey()).value / 1e9
    print(f"Current balance: {balance} SOL")
    
    if balance < AMOUNT_SOL + 0.000005:
        print("Insufficient balance!")
        sys.exit(1)
    
    # Create transfer
    lamports = int(AMOUNT_SOL * 1e9)
    transfer_ix = transfer(
        TransferParams(
            from_pubkey=sender_keypair.pubkey(),
            to_pubkey=Pubkey.from_string(RECIPIENT),
            lamports=lamports
        )
    )
    
    # Build and send transaction
    recent_blockhash = client.get_latest_blockhash().value.blockhash
    transaction = Transaction.new_with_payer([transfer_ix], sender_keypair.pubkey())
    transaction.sign([sender_keypair], recent_blockhash)
    
    result = client.send_transaction(transaction)
    signature = result.value
    
    print(f"✓ Transaction sent!")
    print(f"Signature: {signature}")
    print(f"Explorer: https://explorer.solana.com/tx/{signature}?cluster={NETWORK}")

if __name__ == "__main__":
    main()
```

## Summary

This skill enables safe and efficient SOL transfers on the Solana blockchain. Always prioritize security, validate inputs, test on devnet first, and provide clear feedback to users. The modular approach allows for easy extension to support SPL tokens and other Solana operations.
