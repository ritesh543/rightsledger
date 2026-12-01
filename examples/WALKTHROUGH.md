# RightsLedger worked example

`scenario.json` supplies the example inputs. Serialize the relevant object or array as a string for each `_json` argument. Use separate Studio test wallets for the participant roles in the workflow.

1. Register a root asset with an empty parent array and a second asset using the root ID as its parent. Provide each asset's SHA-256 digest and terms JSON.
2. The applicant calls `open_clearance(derived_id, "release", scope_json, 900, 3600)`.
3. Read its snapshot hash with `get_clearance(id)`. Call `review_source(id, source_id, snapshot_hash)` once for every source and then `finalize_clearance(id)`.
4. The root owner calls `update_terms(root_id, 1, revised_terms_json)`. Read the earlier clearance again and check that its current status is `STALE`.
