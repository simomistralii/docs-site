---
title: Getting started
---

# Getting started

Pick the question you care about, read the labs in the order below, and install only the ones you want to run. Every lab works on its own.

## 1. Choose a path

**What makes a problem hard, and what can a proof guarantee?**

1. [np-lab](labs/np-lab/index.md): ten NP-hard problems, exact solvers, reductions and benchmarks.
2. [pcc-lab](labs/pcc-lab/index.md): a tiny language whose verifier writes certificates that a small checker re-checks.

**Why is a private key safe, and is the curve behind it sound?**

1. [ecdlp-lab](labs/ecdlp-lab/index.md): scalar multiplication, and the measured cost of reversing it.
2. [curvecheck](labs/curvecheck/index.md): six standard curves audited, from their seeds to a verdict.
3. [hd-wallet-lab](labs/hd-wallet-lab/index.md): from one BIP-39 phrase to addresses on four chains, checked against the published vectors.
4. [walletlab](labs/walletlab/index.md): a browser wallet that keeps keys on your device.

**How do you read a chain without trusting a provider?**

1. [watchlab](labs/watchlab/index.md): balances of public addresses, with key material refused.
2. [registry-lab](labs/registry-lab/index.md): the chain facts (IDs, genesis hashes, tokens, ABIs) and where each one comes from.
3. [rpc-mesh](labs/rpc-mesh/index.md): several nodes you run, used as one endpoint.
4. [chainlab](labs/chainlab/index.md): reads, indexing and analysis through your own nodes.
5. [indexer-lab](labs/indexer-lab/index.md): address history, every block checked before it is stored.
6. [explorerlab](labs/explorerlab/index.md): a block explorer that reads only your nodes.
7. [orchestra-lab](labs/orchestra-lab/index.md): all of it on your machine with one command, Bitcoin Core, geth and a Solana validator included.

## 2. Install what you want to run

The Python labs need Python 3.10 or newer; walletlab needs Node.js, and orchestra-lab needs Docker with Compose v2 on an x86-64 machine. These commands are the ones each lab's own README gives.

<!-- install:start -->
| Lab | Install | Needs |
| --- | --- | --- |
| [np-lab](labs/np-lab/index.md) | `pip install np-hard-lab` | Python 3.10+ |
| [pcc-lab](labs/pcc-lab/index.md) | `pip install pcc-lab` | Python 3.10+ |
| [ecdlp-lab](labs/ecdlp-lab/index.md) | `pip install ecdlp-lab` | Python 3.10+ |
| [curvecheck](labs/curvecheck/index.md) | `python -m curvecheck report` (from a clone) | Python 3.10+ |
| [hd-wallet-lab](labs/hd-wallet-lab/index.md) | `pip install hd-wallet-lab` | Python 3.10+ |
| [walletlab](labs/walletlab/index.md) | `npm install && npm run dev` (from a clone) | Node.js |
| [watchlab](labs/watchlab/index.md) | `pip install watchlab` | Python 3.10+ |
| [chainlab](labs/chainlab/index.md) | `pip install chainlab` | Python 3.10+ |
| [explorerlab](labs/explorerlab/index.md) | `explorerlab serve` (from a clone) | Python 3.10+ |
| [registry-lab](labs/registry-lab/index.md) | `pip install git+https://github.com/simomistralii/registry-lab` | Python 3.10+ |
| [rpc-mesh](labs/rpc-mesh/index.md) | `pip install git+https://github.com/simomistralii/rpc-mesh` | Python 3.10+ |
| [indexer-lab](labs/indexer-lab/index.md) | `pip install git+https://github.com/simomistralii/indexer-lab` | Python 3.10+ |
| [orchestra-lab](labs/orchestra-lab/index.md) | `./orchestra demo` (from a clone) | Docker with Compose v2, x86-64 |
| [uol](labs/uol/index.md) | `cargo build --release` (Rust 1.75+ and Python 3.10+; no network access needed to build) | Python 3.10+ |
<!-- install:end -->

## 3. Follow the lab's own quick start

Each lab page starts with the lab's README, which has its quick start, its examples and a section on what it does not do. If a command on this site and the lab's repository ever disagree, the repository is right: this site is a copy at a [pinned commit](about.md#pinned-commits).
