# Vyper Upgradeable Smart Contract (ERC1967 Proxy)

This repo demonstrates an **upgradeable smart contract system in Vyper** using the **ERC1967 proxy pattern**.

Instead of deploying a new contract every time logic changes, we deploy a **Proxy** contract once and upgrade the **Implementation** contract behind it.

---

## 📁 Project Structure

- `src/ERC1967.vy`  
  ERC1967 proxy contract (stores implementation address + upgrade logic)

- `src/counter_one.vy`  
  First implementation contract (`V1`)

- `src/counter_two.vy`  
  Second implementation contract (`V2`) used for upgrade

- `script/deploy.py`  
  Deploys proxy + performs upgrade demo

---

## 🧠 How It Works

1. Deploy implementation V1 (`counter_one`)
2. Deploy proxy (`ERC1967`) pointing to V1
3. Interact with proxy using V1 ABI
4. Deploy implementation V2 (`counter_two`)
5. Upgrade proxy to point to V2
6. Interact with proxy using V2 ABI

✅ Proxy address stays the same  
✅ Storage/state remains in proxy  
✅ Only logic implementation changes

---

## 🚀 Run Deployment Script

```bash
mox run script/deploy.py
