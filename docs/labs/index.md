---
title: All labs
---

# All labs

Every lab, grouped the way the [overview](../overview.md) groups them. The commit link shows exactly which version of the lab this site copied. All the labs are MIT licensed; the Python labs run on Python 3.10 or newer, and walletlab is TypeScript and runs in the browser.

<!-- labs:start -->
## Complexity and proof

| Lab | What it is | Install | Pinned commit |
| --- | --- | --- | --- |
| [np-lab](np-lab/index.md) | A P vs NP research bench (hard instances, a claim checker, circuit complexity, checked proofs, Lean) on top of solvers for ten NP-hard problems | `pip install np-hard-lab` | [`2ad4348`](https://github.com/simomistralii/np-lab/tree/2ad434826e76e89e0cbbe29c4c0be51d3c68236e) |
| [pcc-lab](pcc-lab/index.md) | A tiny language whose verifier writes certificates a small checker re-checks | `pip install pcc-lab` | [`3d651db`](https://github.com/simomistralii/pcc-lab/tree/3d651dbbf315cc17f163595169c1de77090aeead) |

## Elliptic curves

| Lab | What it is | Install | Pinned commit |
| --- | --- | --- | --- |
| [ecdlp-lab](ecdlp-lab/index.md) | Elliptic curve scalar multiplication, and the measured cost of reversing it | `pip install ecdlp-lab` | [`53aa5e0`](https://github.com/simomistralii/ecdlp-lab/tree/53aa5e0b5b656dfbb672978fe0d10ac480e10b30) |
| [curvecheck](curvecheck/index.md) | Curve forensics for six curves: seeds re-derived, SafeCurves criteria, a verdict per curve | `pip install curvecheck` | [`f8211f1`](https://github.com/simomistralii/curvecheck/tree/f8211f1b2a5dce6d917a060235c89a38bdfa3682) |

## Keys and wallets

| Lab | What it is | Install | Pinned commit |
| --- | --- | --- | --- |
| [hd-wallet-lab](hd-wallet-lab/index.md) | BIP-39, BIP-32 and SLIP-0010 derivation for four chains, checked against the published vectors | `pip install hd-wallet-lab` | [`5678028`](https://github.com/simomistralii/hd-wallet-lab/tree/5678028f56494d2d6a5c99066816d1617e213c9a) |
| [walletlab](walletlab/index.md) | A non-custodial browser wallet for five chains: keys encrypted and used on your device, transactions sent only to the nodes you configure | `npm install && npm run dev` (from a clone) | [`35dd199`](https://github.com/simomistralii/walletlab/tree/35dd199dff33c9496fb87538cceea34dca28753d) |

## Reading chains

| Lab | What it is | Install | Pinned commit |
| --- | --- | --- | --- |
| [watchlab](watchlab/index.md) | Read-only balances for public addresses, with key material refused | `pip install watchlab` | [`43046b3`](https://github.com/simomistralii/watchlab/tree/43046b37c1586b34529dfedec100ac2fde4463b6) |
| [chainlab](chainlab/index.md) | Multi-chain reads, indexing and analysis through nodes you run yourself | `pip install chainlab` | [`4f5c711`](https://github.com/simomistralii/chainlab/tree/4f5c7118def3fecde174c08f2451af2106465e2d) |
| [explorerlab](explorerlab/index.md) | A block explorer for eleven chains, built on chainlab, that reads only the nodes you configure | `pip install explorerlab` | [`ac84c5f`](https://github.com/simomistralii/explorerlab/tree/ac84c5f73d3e2248887b70a6051e7542a787baed) |

## Chain infrastructure

| Lab | What it is | Install | Pinned commit |
| --- | --- | --- | --- |
| [registry-lab](registry-lab/index.md) | Chain IDs, genesis hashes, CAIP-2 ids, endpoints, tokens and ERC ABIs for 22 chains, each fact quoted from a pinned source and re-derived where possible | `pip install registry-lab` | [`a7f70ec`](https://github.com/simomistralii/registry-lab/tree/a7f70ecdead6f2b2ddcfb9394486ebf63de46af4) |
| [rpc-mesh](rpc-mesh/index.md) | Fallback, rotation, health checks and quorum over several nodes you run, as a library, a CLI and a local endpoint | `pip install rpc-mesh` | [`3d48d61`](https://github.com/simomistralii/rpc-mesh/tree/3d48d61c13235f3037c8ca61691d600b16be3d2b) |
| [indexer-lab](indexer-lab/index.md) | A self-hosted indexer for EVM chains, Bitcoin, Litecoin, Dogecoin and Solana: transfers, UTXO spends and balance changes by address, every block checked before it is stored, reorgs rolled back, a local query API | `pip install "indexer-lab[fast]"` | [`fe8331f`](https://github.com/simomistralii/indexer-lab/tree/fe8331f4acf02b8fdca8802abf67c456b04a04d8) |
| [orchestra-lab](orchestra-lab/index.md) | Docker Compose and Kubernetes for Bitcoin Core (regtest), geth (dev), a Solana test validator, rpc-mesh and indexer-lab: pinned official images, nodes with no route out, and a demo that checks everything end to end | `./orchestra demo` (from a clone) | [`283c0c8`](https://github.com/simomistralii/orchestra-lab/tree/283c0c82065927bbc7dffd478ee107178c4a1f35) |
| [uol](uol/index.md) | A wallet language with one canonical AST across English, French and Arabic, every address checked, every secret handled by a Rust signer that runs inside uol and keeps the phrase, the seed and the private keys there, so the Python sidecar only ever sees a handle, every freed block wiped first, with no core file and no other process reading its memory, every transaction simulated before it is sent, every message signed in its chain's own format (EIP-191, BIP-137, BIP-322 for Taproot addresses, Solana off-chain messages) and never as a bare digest that could be a transaction's, EIP-712 typed data held to one chain, with permits and marketplace orders refused unless the program asks, with the token transfers and approvals it would make read from a trace on the node, inclusion proven by SPV (with Bitcoin headers checked from a checkpoint by the consensus rules, on the chain with the most work among your nodes), EVM transactions and their receipts proven from the block's own roots, Solana transactions proven by their signatures (with the slot and the outcome labelled as the nodes' word, since Solana has no light client to check them against), and EIP-1186, Ethereum's consensus light client checked against the sync committee's BLS signatures (Altair to Fulu, on the specification's own tests), carrying on from what it verified the run before, with balances proven at the block the committee signed, PSBT and air-gapped EVM and Solana signing as QR text, animated QR codes included (ERC-4527, Keystone's sol-sign-request, BCR-2020-005's fountain code), Taproot, MuSig2 (also across machines, BIP-373, and signed in parallel with a PSBT combiner, its secret nonce sealed inside the Rust signer with ChaCha20-Poly1305, which signs with it once) and FROST k-of-n signing (RFC 9591, with a dealer or a key no one ever holds, each share read and kept by the Rust signer alone), Shamir backups and social recovery among groups of guardians, backups sealed to a hybrid post-quantum key (ML-KEM-768 with secp256k1) that a future quantum computer cannot open, key rotation with a proof signed by both keys, post-quantum signatures on packages, the audit log and the SBOM, contract calls and events decoded with a local ABI (a signature, a standard ABI or a JSON ABI file), try ... catch that never catches a broken rule, wait_tx that waits for a transaction with a bound, streams of new blocks and events over several nodes read by a for loop, the tokens an address holds found from the node's own logs (ERC-20, ERC-721, ERC-1155 and SPL), with no explorer or token list and a mark on tokens it only ever received, the approvals still in force with the transaction that revokes each, a security checkup of an address in one call (its own code, risky approvals, fake tokens), and a refusal to sign an unlimited approval, one for a whole collection or one to an address with no code unless the program says so, a local language model declared like a node and never asked when signing, modules called in process from Python, JavaScript and Go, integers that are refused rather than wrapped when they pass 64 bits, on every target, a recursion or a nesting too deep refused with a code rather than a crash, functions compiled to WebAssembly, declared types checked wherever a value is bound, functions that see only their own names and the program's, a debugger with breakpoints and stepping, in the terminal or in an editor over the Debug Adapter Protocol (uol dap), try ... catch compiled to JavaScript, a Rust target, a Java target for the JVM, test networks on SLIP-44's coin type 1', an explorerlab configuration written from a program's nodes (uol explorer), agents that plan before they act (plan, act) and talk on a bounded, deterministic schedule (send, receive, schedule), seeds and shares kept in locked memory, secret-dependent branches traced with Valgrind (ctgrind), coverage-guided fuzzing of its parsers with no fuzzing library, the specification's dotted constructors as sugar, Hash, Finality, Network, Amount, ChainId, FeeRate, Signature and addresses bound to a chain checked as values, curves audited through curvecheck (BN254 and BLS12-381 as pairing curves), capabilities declared per function and per agent, a language server that explains each refusal in the program's own language, agents that keep a memory between runs and the specification's seven crypto agents, written in UOL: propose_patch, which proposes safe repairs to a program and never applies them, watch, one wake per balance change, audit_curve, a continuous audit of the curves it signs with, detect_attack, which finds a reused ECDSA nonce, a missing chain id or a malleable signature in an account's own transactions, reorg_guardian, which alerts on a reorganisation of three blocks or more, scam_detector, which names an address that resembles one you know and runs the checkup on EVM chains, and pqc_migrator, which finds the addresses whose public key is already on a chain and writes a post-quantum migration plan, a spending budget per chain that refuses a signature which would pass it, Groth16 zero-knowledge proofs on BN254 and BLS12-381 verified locally (the same answers as Ethereum's pairing precompile), EIP-4844 KZG proofs checked against a trusted setup the program declares, a dudect-style constant-time test of every secret operation (ML-KEM opening: no leak seen above a measured noise floor, so not called constant time), and 355 refusal codes | `cargo build --release` (Rust 1.75+ and Python 3.10+; no network access needed to build) | [`33500e5`](https://github.com/simomistralii/uol/tree/33500e51896268bee194dd8f3a87d3db8b3a4beb) |

## Security

| Lab | What it is | Install | Pinned commit |
| --- | --- | --- | --- |
| [sec-lab](sec-lab/index.md) | Coverage-guided fuzzing of the labs' parsers, differential tests between labs that read the same formats, and dudect timing and code-path checks on secret-handling code, with every finding fixed upstream | `pip install sec-lab` | [`72e7f23`](https://github.com/simomistralii/sec-lab/tree/72e7f2320de8c9bfbf6700ecdf38b97317c21701) |
<!-- labs:end -->
