---
title: "Cosmos and Cardano"
lab: "chainlab"
source: "https://github.com/simomistralii/chainlab/blob/4f5c7118def3fecde174c08f2451af2106465e2d/docs/cosmos-cardano.md"
commit: "4f5c7118def3fecde174c08f2451af2106465e2d"
---

<div class="lab-source" markdown="0">Imported from <a href="https://github.com/simomistralii/chainlab/blob/4f5c7118def3fecde174c08f2451af2106465e2d/docs/cosmos-cardano.md"><code>simomistralii/chainlab/docs/cosmos-cardano.md</code></a> at commit <a href="https://github.com/simomistralii/chainlab/tree/4f5c7118def3fecde174c08f2451af2106465e2d"><code>4f5c711</code></a>. This page is a copy: the repository is the source of truth.</div>
# Cosmos and Cardano

Two chains that are not configuration. Their nodes do not speak the EVM or the
Bitcoin RPC, so each needs an adapter implementing the same interface.

## Cosmos: implemented, tested against recorded shapes

`kind: "cosmos"` talks to a Cosmos SDK node's REST gateway, which is JSON over
HTTP. The endpoint policy applies exactly as it does to a JSON-RPC endpoint:
`rpc.HttpJsonClient` refuses hosted providers by name and refuses a non-local
address unless you set `allow_nonlocal`.

| What | Path |
| --- | --- |
| height | `/cosmos/base/tendermint/v1beta1/blocks/latest` |
| block by height | `/cosmos/base/tendermint/v1beta1/blocks/{height}` |
| balances | `/cosmos/bank/v1beta1/balances/{address}` |
| transaction | `/cosmos/tx/v1beta1/txs/{hash}` |
| node info | `/cosmos/base/tendermint/v1beta1/node_info` |
| any module query | `chainlab call --chain cosmos --to /cosmos/bank/v1beta1/supply/by_denom?denom=uatom` |

```json
{"key": "cosmos", "kind": "cosmos", "name": "Cosmos Hub", "symbol": "ATOM",
 "network": "mainnet", "default_endpoint": "http://127.0.0.1:1317",
 "decimals": 6, "finality_depth": 1, "denom": "uatom"}
```

It does **not** sign or broadcast. A Cosmos transaction is protobuf: a `TxBody`,
an `AuthInfo` with a fee and a sign mode, and a secp256k1 signature over a
canonical sign doc. A half-built encoder produces transactions a node rejects,
so the adapter refuses with a message saying what it would take. It also does
not decode messages inside a block: the index records transaction hashes and
the block, and `block_bundle` marks each transaction `decoded: False` rather
than inventing a sender and an amount.

**What was tested, and what was not.** `tests/test_adapter_cosmos.py` runs the
adapter against recorded responses written from the Cosmos SDK REST
documentation: height, status, a block with two transactions, balances in two
denoms (only the chain's own is reported), a transaction's height and status,
the refusal of a block-by-hash, the refusal of broadcast, a module query, and
the refusal of a hosted gateway. **No gaiad ran here**, so this is "parsed and
normalised against the documented shapes", not "verified against a live chain".

## Cardano: not implemented, and why

Cardano is the one chain in the brief this project does not have an adapter for,
and the reason is structural rather than a matter of time:

- A `cardano-node` does not expose HTTP or JSON-RPC. It speaks Ouroboros
  mini-protocols over a local socket (or TCP), with CBOR-encoded messages. A
  client for that is a separate implementation of the node-to-client protocol,
  not a few HTTP calls.
- The usual convenient surfaces are hosted services (Blockfrost and friends),
  which the endpoint policy refuses by design, and which would make the project
  depend on exactly what it promises not to need.
- The other local option is `cardano-db-sync`, which fills a Postgres database
  from a node. That is a legitimate design: chainlab could read that database
  the way it reads its own index. It is a real piece of work with its own
  schema, and it was not done here.

So `kind: "cardano"` is refused at load time with the list of kinds that exist.
That is the honest state: a stub adapter that returned empty blocks would look
like support and be worse than an error.

What it would take, if you want it: an Ouroboros node-to-client client (CBOR,
handshake, chain-sync, block-fetch, local-state-query), or a `cardano-db-sync`
reader adapter with the same interface as the others. Neither is a small change,
and neither was attempted.
