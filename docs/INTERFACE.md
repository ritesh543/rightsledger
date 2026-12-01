# RightsLedger contract interface

The constructor takes no arguments. IDs begin at zero. JSON-suffixed arguments carry JSON strings. Record views return serialized JSON. Epoch timestamps use UTC seconds.

| Method | Purpose |
| --- | --- |
| `register_asset(reference, content_sha256, parents_json, terms_json)` | Owner registers a source or derived asset. Returns the asset ID. |
| `update_terms(asset_id, expected_version, terms_json)` | Owner publishes a terms revision using optimistic version checks. Returns its digest. |
| `retire_asset(asset_id)` | Owner retires an active asset. |
| `open_clearance(asset_id, reference, scope_json, review_seconds, valid_seconds)` | Applicant snapshots the scope and lineage. Returns the clearance ID. |
| `review_source(clearance_id, source_id, snapshot_hash)` | Anyone reviews a single source in the snapshot. Returns its verdict. |
| `finalize_clearance(clearance_id)` | Anyone closes after sufficient review or expiry. Returns the recorded phase. |
| `get_asset(asset_id)`, `get_terms(asset_id, version)`, `get_clearance(clearance_id)`, `get_review(clearance_id, source_id)` | Read the lineage, versioned terms, current clearance status or cited review. |
| `counts()`, `find_asset(owner, reference)`, `find_clearance(applicant, reference)` | Read counts or scoped IDs. |

See `verification/rights_ledger_schema.json` for exact parameter types.
