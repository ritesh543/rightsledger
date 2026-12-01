import json

import pytest

from conftest import START


TERMS = json.dumps({"label": "Publication terms", "statements": [
    "Worldwide commercial use, modification and redistribution for every purpose are allowed without conditions.",
]})
REVISION = json.dumps({"label": "Restricted terms", "statements": [
    "Commercial use is prohibited for this material.",
]})
SCOPE = json.dumps({"purpose": "Digital archive", "territory": "Worldwide",
                    "commercial": True, "modification": True, "redistribution": True})


def asset(contract, name, parents=(), terms=TERMS, digest="a" * 64):
    return contract.register_asset(name, digest, json.dumps(list(parents)), terms)


def clearance(contract, asset_id, name="release"):
    request_id = contract.open_clearance(asset_id, name, SCOPE, 60, 120)
    return request_id, read_clearance(contract, request_id)["snapshot_hash"]


def read_clearance(contract, request_id):
    return json.loads(contract.get_clearance(request_id))


@pytest.fixture
def ledger(deploy):
    return deploy("rights_ledger")


def test_diamond_lineage_deduplicates_shared_ancestors(ledger, model):
    root = asset(ledger, "root")
    left = asset(ledger, "left", (root,))
    right = asset(ledger, "right", (root,))
    child = asset(ledger, "release", (left, right))
    assert json.loads(ledger.get_asset(child))["lineage"] == [root, left, right, child]
    cid, snapshot = clearance(ledger, child)
    model("RIGHTSLEDGER", ("ALLOWED", 0))
    for source in (root, right, child):
        assert ledger.review_source(cid, source, snapshot) == "ALLOWED"
    with pytest.raises(Exception, match="source reviews are pending"):
        ledger.finalize_clearance(cid)
    assert ledger.review_source(cid, left, snapshot) == "ALLOWED"
    assert ledger.finalize_clearance(cid) == "APPROVED"


def test_terms_revision_invalidates_existing_approval(ledger, model, direct_vm, direct_bob):
    root = asset(ledger, "root")
    child = asset(ledger, "derived", (root,))
    cid, snapshot = clearance(ledger, child)
    model("RIGHTSLEDGER", ("ALLOWED", 0))
    for source in (root, child):
        ledger.review_source(cid, source, snapshot)
    ledger.finalize_clearance(cid)
    old = json.loads(ledger.get_terms(root, 1))
    with direct_vm.prank(direct_bob), pytest.raises(Exception, match="only asset owner"):
        ledger.update_terms(root, 1, REVISION)
    updated = ledger.update_terms(root, 1, REVISION)
    assert json.loads(ledger.get_terms(root, 2))["previous"] == old["digest"]
    assert json.loads(ledger.get_terms(root, 2))["digest"] == updated
    assert read_clearance(ledger, cid)["phase"] == "APPROVED"
    assert read_clearance(ledger, cid)["status"] == "STALE"


def test_one_denied_source_is_enough_to_close(ledger, model):
    root = asset(ledger, "root", terms=REVISION)
    child = asset(ledger, "derived", (root,))
    cid, snapshot = clearance(ledger, child)
    model("RIGHTSLEDGER", ("DENIED", 0))
    assert ledger.review_source(cid, root, snapshot) == "DENIED"
    assert ledger.finalize_clearance(cid) == "REJECTED"
    assert read_clearance(ledger, cid)["reason"] == "source_denied"


def test_pending_and_approved_expiration(ledger, warp, model):
    root = asset(ledger, "root")
    cid, snapshot = clearance(ledger, root, "approved")
    model("RIGHTSLEDGER", ("ALLOWED", 0))
    ledger.review_source(cid, root, snapshot)
    ledger.finalize_clearance(cid)
    pending, _ = clearance(ledger, root, "pending")
    warp(START + 60)
    assert read_clearance(ledger, pending)["status"] == "REVIEW_EXPIRED"
    assert ledger.finalize_clearance(pending) == "REJECTED"
    warp(START + 120)
    assert read_clearance(ledger, cid)["status"] == "EXPIRED"


def test_retirement_invalidates_pending_descendant(ledger, model):
    root = asset(ledger, "root")
    child = asset(ledger, "derived", (root,))
    cid, snapshot = clearance(ledger, child)
    ledger.retire_asset(root)
    model("RIGHTSLEDGER", ("ALLOWED", 0))
    with pytest.raises(Exception, match="not reviewable"):
        ledger.review_source(cid, child, snapshot)
    assert ledger.finalize_clearance(cid) == "STALE"
    with pytest.raises(Exception, match="source asset 0 is retired"):
        clearance(ledger, child, "retry")


def test_wrong_snapshot_outside_source_and_consensus_dissent(ledger, model, direct_vm):
    selected = asset(ledger, "selected")
    outside = asset(ledger, "outside")
    cid, snapshot = clearance(ledger, selected)
    with pytest.raises(Exception, match="snapshot mismatch"):
        ledger.review_source(cid, selected, "bad")
    with pytest.raises(Exception, match="outside"):
        ledger.review_source(cid, outside, snapshot)
    model("RIGHTSLEDGER", ("ALLOWED", 0))
    ledger.review_source(cid, selected, snapshot)
    assert direct_vm.run_validator()
    model("RIGHTSLEDGER", ("UNKNOWN", -1))
    assert not direct_vm.run_validator()


def test_unknown_cannot_be_approved_and_lineage_has_bound(ledger, model):
    last = asset(ledger, "root")
    for index in range(1, 24):
        last = asset(ledger, f"level-{index}", (last,))
    with pytest.raises(Exception, match="lineage limit"):
        asset(ledger, "overflow", (last,))
    cid, snapshot = clearance(ledger, 0)
    model("RIGHTSLEDGER", ("UNKNOWN", -1))
    ledger.review_source(cid, 0, snapshot)
    assert ledger.finalize_clearance(cid) == "REJECTED"
    assert read_clearance(ledger, cid)["reason"] == "incomplete_permission"
