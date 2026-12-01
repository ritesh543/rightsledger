# RightsLedger on StudioNet

The recorded deployment finalized with majority agreement on StudioNet, chain ID 61999. The source in this package matches the deployed source bytes. [Contract Explorer](https://explorer-studio.genlayer.com/address/0x290d25798D61bdD3961502FAcAB35F42A1cEa0A4) · [Deployment receipt](https://explorer-studio.genlayer.com/tx/0xde7bf82cf7ac00d9ec0bafce544d0ffb9bcb55617f035503776676d96847724e)

## Deploy another instance

1. Open [GenLayer Studio](https://studio.genlayer.com/contracts) and select StudioNet.
2. Upload `contracts/rights_ledger.py` under **Contracts** and open **Run and Debug**.
3. Use **Normal (Full Consensus)** and deploy with zero constructor arguments. Verify the finalized receipt and successful execution.
4. Read `counts()` for the initial record totals.

Run `make smoke` to check the source, ABI and receipt of the recorded deployment. It makes read-only public RPC calls and uses no wallet.
