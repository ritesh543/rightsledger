# RightsLedger — Evidence-Based Release Clearance on GenLayer

A GenLayer Intelligent Contract that reviews reuse permissions across an asset’s source lineage and invalidates clearances when a source’s terms change or it is retired.

## StudioNet deployment

- **Address** `0x290d25798D61bdD3961502FAcAB35F42A1cEa0A4`
- **Chain ID** 61999
- **Contract source** `contracts/rights_ledger.py`
- **Deployment** [Explorer](https://explorer-studio.genlayer.com/address/0x290d25798D61bdD3961502FAcAB35F42A1cEa0A4) · [Finalized receipt](https://explorer-studio.genlayer.com/tx/0xde7bf82cf7ac00d9ec0bafce544d0ffb9bcb55617f035503776676d96847724e)

## Test the package

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make check
make smoke
```

The first Direct Mode run downloads the pinned GenVM SDK. `make check` compiles and tests the contract and verifies the release manifest. `make smoke` rechecks the deployed source, schema and receipt.

[Interface](docs/INTERFACE.md) · [Deployment](docs/DEPLOYMENT.md) · [Worked example](examples/WALKTHROUGH.md) · [Test report](verification/TEST_REPORT.md)
