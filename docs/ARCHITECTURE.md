# Architecture

RightsLedger uses one bounded JSON evidence packet per review. The leader and validators independently classify each rule. The contract verifies the shape, verdict vocabulary and citation bounds and requires exact agreement over the resulting ordered checks. Text and model responses supply the adjudicated findings. Ranking, permissions, credit amounts and state transitions are computed in deterministic Python.

## Lifecycle

An asset stores a declared content digest, its owner and an immutable list of earlier parent IDs. The lineage includes the asset itself and deduplicates shared ancestors, with a maximum of 24 inputs. Each terms update appends a new version linked to the previous terms digest.

A request freezes a proposed use and every source version. Validators review one source per transaction. Any explicit denial can close the request. Every source must be allowed for approval. Pending reviews have a deadline and approvals have a validity window. A version change or source retirement makes affected requests stale on their next read or write. The historical result and review citations remain available.
