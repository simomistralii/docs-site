---
title: How the labs fit together
---

# How the labs fit together

The labs start from mathematics and end at a chain read on your own node. The first groups ask why something is hard or safe; the later ones use those answers to read blockchains without trusting a third party.

![How the labs relate: one row per group, arrows for the code dependencies and dashed arrows for links that are only planned](assets/map.svg)

## The six groups

**Complexity and proof.** [np-lab](labs/np-lab/index.md) shows where brute force hits the exponential wall, and [pcc-lab](labs/pcc-lab/index.md) writes proofs that a small checker re-checks without trusting the verifier.

**Elliptic curves.** [ecdlp-lab](labs/ecdlp-lab/index.md) measures why Q = k·P is easy one way and infeasible the other, and [curvecheck](labs/curvecheck/index.md) audits six standard curves, from their seeds to a plain-words verdict.

**Keys and wallets.** [hd-wallet-lab](labs/hd-wallet-lab/index.md) derives addresses on four chains from one phrase, and [walletlab](labs/walletlab/index.md) is a browser wallet that signs on your device and talks only to the nodes you configure.

**Reading chains.** [watchlab](labs/watchlab/index.md) reads balances of public addresses and refuses keys, [chainlab](labs/chainlab/index.md) reads chains through nodes you run yourself, and [explorerlab](labs/explorerlab/index.md) is a block explorer built on chainlab that reads nothing else.

**Chain infrastructure.** [registry-lab](labs/registry-lab/index.md) is the one table of chain IDs, genesis hashes, endpoints, tokens and ABIs the other labs can share, with a pinned source quoted for every fact. [rpc-mesh](labs/rpc-mesh/index.md) turns several nodes you run into one dependable endpoint, with fallback, health checks and quorum. [indexer-lab](labs/indexer-lab/index.md) builds each address's history on EVM chains, Bitcoin, Litecoin, Dogecoin and Solana from your own nodes, checking every block before it stores it. [orchestra-lab](labs/orchestra-lab/index.md) starts Bitcoin Core, geth, a Solana validator, rpc-mesh and indexer-lab with one command, on Docker Compose or Kubernetes, then sends transactions on every chain and checks that the nodes, the mesh and the index all agree.

**Security.** [sec-lab](labs/sec-lab/index.md) attacks the other labs from outside: a coverage-guided fuzzer on every parser that reads bytes it did not write, differential tests wherever two labs implement the same format, and dudect timing and code-path checks on the code that handles secrets. Every finding is fixed in the lab it came from and kept as a regression test.

## The links between them

The map draws a solid arrow only where one lab's package declares another as a dependency, and a dashed arrow where a lab's own docs describe a link that is not wired yet.

<!-- links:start -->
| From | To | Kind | Why |
| --- | --- | --- | --- |
| [explorerlab](labs/explorerlab/index.md) | [chainlab](labs/chainlab/index.md) | depends on | explorerlab declares chainlab>=0.3.0 as its runtime dependency (at [`ddad175`](https://github.com/simomistralii/explorerlab/tree/ddad175a150e14be17423a08cf526d09949b1e29)) |
| [rpc-mesh](labs/rpc-mesh/index.md) | [chainlab](labs/chainlab/index.md) | planned | rpc-mesh docs/chainlab-migration.md lists what chainlab would swap; chainlab is unchanged so far (at [`3d48d61`](https://github.com/simomistralii/rpc-mesh/tree/3d48d61c13235f3037c8ca61691d600b16be3d2b)) |
| [indexer-lab](labs/indexer-lab/index.md) | [registry-lab](labs/registry-lab/index.md) | depends on | indexer-lab pins registry-lab at a commit for chain identities and token ABIs (at [`fe8331f`](https://github.com/simomistralii/indexer-lab/tree/fe8331f4acf02b8fdca8802abf67c456b04a04d8)) |
| [indexer-lab](labs/indexer-lab/index.md) | [rpc-mesh](labs/rpc-mesh/index.md) | depends on | indexer-lab pins rpc-mesh at a commit and reads every node through it (at [`fe8331f`](https://github.com/simomistralii/indexer-lab/tree/fe8331f4acf02b8fdca8802abf67c456b04a04d8)) |
| [indexer-lab](labs/indexer-lab/index.md) | [explorerlab](labs/explorerlab/index.md) | planned | indexer-lab docs/explorerlab.md describes the API explorerlab could use; explorerlab does not use it yet (at [`fe8331f`](https://github.com/simomistralii/indexer-lab/tree/fe8331f4acf02b8fdca8802abf67c456b04a04d8)) |
| [orchestra-lab](labs/orchestra-lab/index.md) | [indexer-lab](labs/indexer-lab/index.md) | depends on | orchestra-lab pins indexer-lab at a commit and runs it against the nodes it starts (at [`283c0c8`](https://github.com/simomistralii/orchestra-lab/tree/283c0c82065927bbc7dffd478ee107178c4a1f35)) |
| [orchestra-lab](labs/orchestra-lab/index.md) | [rpc-mesh](labs/rpc-mesh/index.md) | depends on | orchestra-lab pins rpc-mesh at the commit indexer-lab pins and puts it in front of the nodes (at [`283c0c8`](https://github.com/simomistralii/orchestra-lab/tree/283c0c82065927bbc7dffd478ee107178c4a1f35)) |
| [orchestra-lab](labs/orchestra-lab/index.md) | [registry-lab](labs/registry-lab/index.md) | depends on | orchestra-lab pins registry-lab at the commit indexer-lab pins and uses it to check each node's chain identity (at [`283c0c8`](https://github.com/simomistralii/orchestra-lab/tree/283c0c82065927bbc7dffd478ee107178c4a1f35)) |
<!-- links:end -->

Every other pair of labs is independent: each installs and runs on its own.

## What the labs have in common

- **Tested.** Each lab has its own test suite in CI; the badges at the top of each lab page show its current state.
- **Stated limits.** Each lab's README says what it does not do or does not verify. Read that part before relying on a lab.
- **Your own nodes.** The chain labs read only the endpoints you configure, and walletlab keeps keys on your device.
