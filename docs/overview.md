---
title: How the labs fit together
---

# How the labs fit together

The labs start from mathematics and end at a chain read on your own node. The first groups ask why something is hard or safe; the later ones use those answers to read blockchains without trusting a third party.

![How the labs relate: one row per group, arrows for the code dependencies and dashed arrows for links that are only planned](assets/map.svg)

## The five groups

**Complexity and proof.** [np-lab](labs/np-lab/index.md) shows where brute force hits the exponential wall, and [pcc-lab](labs/pcc-lab/index.md) writes proofs that a small checker re-checks without trusting the verifier.

**Elliptic curves.** [ecdlp-lab](labs/ecdlp-lab/index.md) measures why Q = k·P is easy one way and infeasible the other, and [curvecheck](labs/curvecheck/index.md) audits six standard curves, from their seeds to a plain-words verdict.

**Keys and wallets.** [hd-wallet-lab](labs/hd-wallet-lab/index.md) derives addresses on four chains from one phrase, and [walletlab](labs/walletlab/index.md) is a browser wallet that signs on your device and talks only to the nodes you configure.

**Reading chains.** [watchlab](labs/watchlab/index.md) reads balances of public addresses and refuses keys, [chainlab](labs/chainlab/index.md) reads chains through nodes you run yourself, and [explorerlab](labs/explorerlab/index.md) is a block explorer built on chainlab that reads nothing else.

**Chain infrastructure.** [registry-lab](labs/registry-lab/index.md) is the one table of chain IDs, genesis hashes, endpoints, tokens and ABIs the other labs can share, with a pinned source quoted for every fact. [rpc-mesh](labs/rpc-mesh/index.md) turns several nodes you run into one dependable endpoint, with fallback, health checks and quorum. [indexer-lab](labs/indexer-lab/index.md) builds each address's history on EVM chains, Bitcoin, Litecoin, Dogecoin and Solana from your own nodes, checking every block before it stores it. [orchestra-lab](labs/orchestra-lab/index.md) starts Bitcoin Core, geth, a Solana validator, rpc-mesh and indexer-lab with one command, on Docker Compose or Kubernetes, then sends transactions on every chain and checks that the nodes, the mesh and the index all agree.

## The links between them

The map draws a solid arrow only where one lab's package declares another as a dependency, and a dashed arrow where a lab's own docs describe a link that is not wired yet.

<!-- links:start -->
| From | To | Kind | Why |
| --- | --- | --- | --- |
| [explorerlab](labs/explorerlab/index.md) | [chainlab](labs/chainlab/index.md) | depends on | explorerlab declares chainlab>=0.3.0 as its runtime dependency (at [`079357e`](https://github.com/simomistralii/explorerlab/tree/079357ef6160563a2ef96ed65e7034da011989d7)) |
| [rpc-mesh](labs/rpc-mesh/index.md) | [chainlab](labs/chainlab/index.md) | planned | rpc-mesh docs/chainlab-migration.md lists what chainlab would swap; chainlab is unchanged so far (at [`20583d2`](https://github.com/simomistralii/rpc-mesh/tree/20583d264b7b5fe32d250f83d67ae63b7eb9341e)) |
| [indexer-lab](labs/indexer-lab/index.md) | [registry-lab](labs/registry-lab/index.md) | depends on | indexer-lab pins registry-lab at a commit for chain identities and token ABIs (at [`de973c3`](https://github.com/simomistralii/indexer-lab/tree/de973c3728cb3ce589d7d6b71d8b748ffb2544bb)) |
| [indexer-lab](labs/indexer-lab/index.md) | [rpc-mesh](labs/rpc-mesh/index.md) | depends on | indexer-lab pins rpc-mesh at a commit and reads every node through it (at [`de973c3`](https://github.com/simomistralii/indexer-lab/tree/de973c3728cb3ce589d7d6b71d8b748ffb2544bb)) |
| [indexer-lab](labs/indexer-lab/index.md) | [explorerlab](labs/explorerlab/index.md) | planned | indexer-lab docs/explorerlab.md describes the API explorerlab could use; explorerlab does not use it yet (at [`de973c3`](https://github.com/simomistralii/indexer-lab/tree/de973c3728cb3ce589d7d6b71d8b748ffb2544bb)) |
| [orchestra-lab](labs/orchestra-lab/index.md) | [indexer-lab](labs/indexer-lab/index.md) | depends on | orchestra-lab pins indexer-lab at a commit and runs it against the nodes it starts (at [`e5cf102`](https://github.com/simomistralii/orchestra-lab/tree/e5cf1024cf76c93e6eaf483c138157c006a56952)) |
| [orchestra-lab](labs/orchestra-lab/index.md) | [rpc-mesh](labs/rpc-mesh/index.md) | depends on | orchestra-lab pins rpc-mesh at the commit indexer-lab pins and puts it in front of the nodes (at [`e5cf102`](https://github.com/simomistralii/orchestra-lab/tree/e5cf1024cf76c93e6eaf483c138157c006a56952)) |
| [orchestra-lab](labs/orchestra-lab/index.md) | [registry-lab](labs/registry-lab/index.md) | depends on | orchestra-lab pins registry-lab at the commit indexer-lab pins and uses it to check each node's chain identity (at [`e5cf102`](https://github.com/simomistralii/orchestra-lab/tree/e5cf1024cf76c93e6eaf483c138157c006a56952)) |
<!-- links:end -->

Every other pair of labs is independent: each installs and runs on its own.

## What the labs have in common

- **Tested.** Each lab has its own test suite in CI; the badges at the top of each lab page show its current state.
- **Stated limits.** Each lab's README says what it does not do or does not verify. Read that part before relying on a lab.
- **Your own nodes.** The chain labs read only the endpoints you configure, and walletlab keeps keys on your device.
