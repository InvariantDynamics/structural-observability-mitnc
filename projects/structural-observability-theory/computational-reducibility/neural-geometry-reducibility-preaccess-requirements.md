# Neural Geometry Pre-Access Requirements v0.1

**Status:** requirements frozen; evidence and access unbound

**Evidence class:** pre-access requirements contract, not prompt, snapshot,
model, or computational-reducibility evidence

**Contract:**
[`neural-geometry-reducibility-preaccess-requirements.v0.1.json`](protocols/neural-geometry-reducibility-preaccess-requirements.v0.1.json)

**Parent conformance:**
[`neural-geometry-reducibility-roster-support-conformance.v0.1.json`](protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json),
canonical SHA-256
`9daf3538324dbd7ff585b82f71f1807b3de54aee22f893625d1bbdd5266c416e`

## Goal and boundary

This slice freezes everything that can be decided before prompt or model-byte
access for the Pythia-410M reducibility experiment:

- the 1,600-record semantic roster;
- the future surface-materialization contract;
- the model-snapshot attestation requirements;
- the prior-consumed-role inventory and disposition requirements;
- the order in which later gates may open.

The validator reconstructs semantic metadata in memory. It does not render or
write prompts, instantiate a tokenizer, list or hash cached snapshot files,
contact Hugging Face, inspect prior prompt inventories, load a model, or read
any measurement role.

## Semantic roster

Each frozen metadata example receives a semantic operation without surface
text. The four domain families use moduli 7, 12, 26, and 17. Source and
nonidentity offset ordinals derive from separate SHA-256 namespaces; the answer
is their modular sum and is unavailable to the future materializer, model, and
observer.

The roster remains balanced at 400 records per domain. Template variants use a
seeded rotation of example index, producing exactly four examples for each of
four variants inside every group. A role-blind SHA-256 rank assigns 1,600
unique surface nonce ranks.

The canonical semantic-roster digest is
`dde7faa2451ee7a022d075f4676c5c0b3c49605d30f0507d25d5eaf31e7ee663`.
The contract also binds role-local digests without emitting the roster as a
tracked artifact.

## Role-leakage firewall

The predecessor's record, group, and template identifiers encode group and
role lineage. They are useful for auditability but unsafe as prompt-rendering
inputs. The future materializer may consume only:

- domain family and modulus;
- source ordinal and offset;
- template variant index;
- role-blind surface nonce rank.

It may not consume record ID, group ID, role, training subpartition, answer,
template lineage ID, matched-condition ID, control seed, or example index.

The future template catalog must use the same grammar and lexical-feature
distribution across roles within each domain. Materialization must demonstrate
zero prompt-byte and token-sequence overlap across roles, zero semantic
round-trip failures, and a maximum token length of 64.

Prompt bytes are frozen as UTF-8, Unicode NFC, LF line endings, and no trailing
newline. Prompt digests cover those exact bytes. Token-sequence digests use
canonical JSON over the ordered integer array, with no special tokens added.

The literal template catalog, materializer implementation, prompt digests, and
token digests remain null.

## Snapshot attestation requirements

The required future attestation binds the exact
`EleutherAI/pythia-410m-deduped` revision already frozen by the consumer design.
It must establish:

- official exact-revision verification;
- an exact file roster;
- complete streaming SHA-256 for every file;
- cache-symlink containment and stable identity while hashing;
- LFS content-address agreement where applicable;
- no model or weight deserialization, tokenizer instantiation, or inference;
- an atomic, complete, outside-Git package with independent replay.

Neural Geometry's reviewed System Resonance attestor is used only as a
byte-attestation implementation pattern. Its G4 package is not reusable
evidence for this experiment. Because no snapshot was inspected in this slice,
the exact file roster and attestation digest remain null, and both cached-byte
and network-metadata access remain false.

## Prior-role disposition requirements

A self-attested reuse boolean is insufficient. A future disposition must bind
a complete source-inventory catalog and compare both exact UTF-8 prompt digests
and token-sequence digests.

Overlap is forbidden with prompts consumed under `METRIC_TRAINING`,
`CALIBRATION`, `PRIMARY_EVALUATION`, `REPLICATION`, or an unscoped/unknown
role. Unknown inventory completeness fails closed. Raw historical prompts and
tokens remain outside Git.

Neural Geometry's reviewed lineage-disposition code supplies a governance
pattern only; it is not a prompt inventory and is not reused as evidence. The
inventory catalog and disposition digest remain null.

## Ordered gates

The next gate is the pre-calibration analysis specification. It must be frozen
before any request for snapshot, inventory, prompt, tokenizer, model, or
measurement access.

After that, the ordered sequence is:

1. obtain separate authorization for snapshot-byte and prior-inventory access;
2. bind and validate both attestations;
3. bind the literal template catalog and materializer implementation;
4. materialize once outside Git;
5. bind and validate prompt/token conformance;
6. implement and hash-bind the consumer model runner.

Skipping or reordering requires a new successor contract. Failure is preserved
and stops the sequence.

## Validation

From the repository root:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.neural_geometry_reducibility_preaccess_requirements_v0_1 \
  --requirements projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-preaccess-requirements.v0.1.json \
  --parent-conformance projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json \
  --binding projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-consumer-binding.v0.1.json \
  --bridge projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json
```

The command emits validation metadata to stdout only. It has no output option
for prompts, tokens, snapshot data, inventories, attestations, or measurements.

## Ontology and rollback

**Classification:** pre-access requirements for one observer-relative proposed
method, not an ontological framework.

The semantic roster is a proposed input distribution, not evidence about the
model. Attestation requirements are not attestations, and source-code alignment
is not evidence reuse.

Rollback removes this contract, validator, tests, document, and index links.
No Neural Geometry file, prompt payload, model cache, prior inventory, or
scientific artifact is changed.
