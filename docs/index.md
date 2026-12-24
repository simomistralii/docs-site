---
title: Home
hide:
  - navigation
  - toc
---

<div class="ss-hero" markdown="0">
  <p class="ss-hero__kicker">simomistralii / labs</p>
  <h1 class="ss-hero__title">Small, tested labs for hard problems</h1>
  <p class="ss-hero__lead">Open-source labs, each built around one hard question: what makes a problem hard, what a proof can guarantee, and what it takes to trust a key, a curve or a chain. Each one is tested, and each one says what it does not do.</p>
</div>

[Get started](getting-started.md){ .md-button .md-button--primary } [How the labs fit together](overview.md){ .md-button } [All labs](labs/index.md){ .md-button }

Every lab page on this site is a copy of that lab's own README and docs, taken from its repository at a pinned commit. Nothing here is rewritten, so the site never says more than the labs do. [About this site](about.md) explains how the copies are made and checked.

## The labs

<!-- labs:start -->
<h3 class="ss-group">Complexity and proof</h3>
<div class="ss-cards">
<a class="ss-card" href="labs/np-lab/index.html" style="--lab: #5ef2ff"><span class="ss-card__name">np-lab</span><span class="ss-card__tag">A workbench for attacking P vs NP.</span><span class="ss-card__sum">A P vs NP research bench (hard instances, a claim checker, circuit complexity, checked proofs, Lean) on top of solvers for ten NP-hard problems</span></a>
<a class="ss-card" href="labs/pcc-lab/index.html" style="--lab: #8b7bff"><span class="ss-card__name">pcc-lab</span><span class="ss-card__tag">Proof-carrying code in miniature.</span><span class="ss-card__sum">A tiny language whose verifier writes certificates a small checker re-checks</span></a>
</div>
<h3 class="ss-group">Elliptic curves</h3>
<div class="ss-cards">
<a class="ss-card" href="labs/ecdlp-lab/index.html" style="--lab: #ff5ec8"><span class="ss-card__name">ecdlp-lab</span><span class="ss-card__tag">Q = k·P: easy one way, 2^128 the other.</span><span class="ss-card__sum">Elliptic curve scalar multiplication, and the measured cost of reversing it</span></a>
<a class="ss-card" href="labs/curvecheck/index.html" style="--lab: #c3f75b"><span class="ss-card__name">curvecheck</span><span class="ss-card__tag">Curve forensics, with the working shown.</span><span class="ss-card__sum">Curve forensics for six curves: seeds re-derived, SafeCurves criteria, a verdict per curve</span></a>
</div>
<h3 class="ss-group">Keys and wallets</h3>
<div class="ss-cards">
<a class="ss-card" href="labs/hd-wallet-lab/index.html" style="--lab: #2ee6a8"><span class="ss-card__name">hd-wallet-lab</span><span class="ss-card__tag">One BIP-39 phrase, two curves, six addresses.</span><span class="ss-card__sum">BIP-39, BIP-32 and SLIP-0010 derivation for four chains, checked against the published vectors</span></a>
<a class="ss-card" href="labs/walletlab/index.html" style="--lab: #ffe14d"><span class="ss-card__name">walletlab</span><span class="ss-card__tag">A wallet that talks only to your nodes.</span><span class="ss-card__sum">A non-custodial browser wallet for five chains: keys encrypted and used on your device, transactions sent only to the nodes you configure</span></a>
</div>
<h3 class="ss-group">Reading chains</h3>
<div class="ss-cards">
<a class="ss-card" href="labs/watchlab/index.html" style="--lab: #4c8dff"><span class="ss-card__name">watchlab</span><span class="ss-card__tag">Public addresses in, balances out.</span><span class="ss-card__sum">Read-only balances for public addresses, with key material refused</span></a>
<a class="ss-card" href="labs/chainlab/index.html" style="--lab: #ffb547"><span class="ss-card__name">chainlab</span><span class="ss-card__tag">A multi-chain platform on nodes you run.</span><span class="ss-card__sum">Multi-chain reads, indexing and analysis through nodes you run yourself</span></a>
<a class="ss-card" href="labs/explorerlab/index.html" style="--lab: #ff7a59"><span class="ss-card__name">explorerlab</span><span class="ss-card__tag">A block explorer that reads only your nodes.</span><span class="ss-card__sum">A block explorer for eleven chains, built on chainlab, that reads only the nodes you configure</span></a>
</div>
<h3 class="ss-group">Chain infrastructure</h3>
<div class="ss-cards">
<a class="ss-card" href="labs/registry-lab/index.html" style="--lab: #2ee6d6"><span class="ss-card__name">registry-lab</span><span class="ss-card__tag">One table of chains, with a source for every fact.</span><span class="ss-card__sum">Chain IDs, genesis hashes, CAIP-2 ids, endpoints, tokens and ERC ABIs for 22 chains, each fact quoted from a pinned source and re-derived where possible</span></a>
<a class="ss-card" href="labs/rpc-mesh/index.html" style="--lab: #e879f9"><span class="ss-card__name">rpc-mesh</span><span class="ss-card__tag">Many nodes you run, used as one.</span><span class="ss-card__sum">Fallback, rotation, health checks and quorum over several nodes you run, as a library, a CLI and a local endpoint</span></a>
<a class="ss-card" href="labs/indexer-lab/index.html" style="--lab: #fb7185"><span class="ss-card__name">indexer-lab</span><span class="ss-card__tag">Full address history from nodes you run.</span><span class="ss-card__sum">A self-hosted indexer for EVM chains, Bitcoin, Litecoin, Dogecoin and Solana: transfers, UTXO spends and balance changes by address, every block checked before it is stored, reorgs rolled back, a local query API</span></a>
<a class="ss-card" href="labs/orchestra-lab/index.html" style="--lab: #fb923c"><span class="ss-card__name">orchestra-lab</span><span class="ss-card__tag">Every node and every lab, with one command.</span><span class="ss-card__sum">Docker Compose and Kubernetes for Bitcoin Core (regtest), geth (dev), a Solana test validator, rpc-mesh and indexer-lab: pinned official images, nodes with no route out, and a demo that checks everything end to end</span></a>
<a class="ss-card" href="labs/uol/index.html" style="--lab: #2ee6d6"><span class="ss-card__name">uol</span><span class="ss-card__tag">One language, eleven chains, and a refusal for every way to get it wrong.</span><span class="ss-card__sum">A wallet language with one canonical AST across English, French and Arabic, every address checked, every secret handled by a Rust signer that runs inside uol and keeps the phrase, the seed and the private keys there, so the Python sidecar only ever sees a handle, every freed block wiped first, with no core file and no other process reading its memory, every transaction simulated before it is sent, every message signed in its chain&#x27;s own format (EIP-191, BIP-137, BIP-322 for Taproot addresses, Solana off-chain messages) and never as a bare digest that could be a transaction&#x27;s, EIP-712 typed data held to one chain, with permits and marketplace orders refused unless the program asks, with the token transfers and approvals it would make read from a trace on the node, inclusion proven by SPV (with Bitcoin headers checked from a checkpoint by the consensus rules, on the chain with the most work among your nodes), EVM transactions and their receipts proven from the block&#x27;s own roots, Solana transactions proven by their signatures (with the slot and the outcome labelled as the nodes&#x27; word, since Solana has no light client to check them against), and EIP-1186, Ethereum&#x27;s consensus light client checked against the sync committee&#x27;s BLS signatures (Altair to Fulu, on the specification&#x27;s own tests), carrying on from what it verified the run before, with balances proven at the block the committee signed, PSBT and air-gapped EVM and Solana signing as QR text, animated QR codes included (ERC-4527, Keystone&#x27;s sol-sign-request, BCR-2020-005&#x27;s fountain code), Taproot, MuSig2 (also across machines, BIP-373, and signed in parallel with a PSBT combiner, its secret nonce sealed inside the Rust signer with ChaCha20-Poly1305, which signs with it once) and FROST k-of-n signing (RFC 9591, with a dealer or a key no one ever holds, each share read and kept by the Rust signer alone), Shamir backups and social recovery among groups of guardians, backups sealed to a hybrid post-quantum key (ML-KEM-768 with secp256k1) that a future quantum computer cannot open, key rotation with a proof signed by both keys, post-quantum signatures on packages, the audit log and the SBOM, contract calls and events decoded with a local ABI (a signature, a standard ABI or a JSON ABI file), try ... catch that never catches a broken rule, wait_tx that waits for a transaction with a bound, streams of new blocks and events over several nodes read by a for loop, the tokens an address holds found from the node&#x27;s own logs (ERC-20, ERC-721, ERC-1155 and SPL), with no explorer or token list and a mark on tokens it only ever received, the approvals still in force with the transaction that revokes each, a security checkup of an address in one call (its own code, risky approvals, fake tokens), and a refusal to sign an unlimited approval, one for a whole collection or one to an address with no code unless the program says so, a local language model declared like a node and never asked when signing, modules called in process from Python, JavaScript and Go, integers that are refused rather than wrapped when they pass 64 bits, on every target, a recursion or a nesting too deep refused with a code rather than a crash, functions compiled to WebAssembly, a language server that explains each refusal in the program&#x27;s own language, agents that keep a memory between runs and the specification&#x27;s seven crypto agents, written in UOL: propose_patch, which proposes safe repairs to a program and never applies them, watch, one wake per balance change, audit_curve, a continuous audit of the curves it signs with, detect_attack, which finds a reused ECDSA nonce, a missing chain id or a malleable signature in an account&#x27;s own transactions, reorg_guardian, which alerts on a reorganisation of three blocks or more, scam_detector, which names an address that resembles one you know and runs the checkup on EVM chains, and pqc_migrator, which finds the addresses whose public key is already on a chain and writes a post-quantum migration plan, a spending budget per chain that refuses a signature which would pass it, Groth16 zero-knowledge proofs on BN254 verified locally (the same answers as Ethereum&#x27;s pairing precompile), a dudect-style constant-time test of every secret operation (ML-KEM opening: no leak seen above a measured noise floor, so not called constant time), and 321 refusal codes</span></a>
</div>
<h3 class="ss-group">Security</h3>
<div class="ss-cards">
<a class="ss-card" href="labs/sec-lab/index.html" style="--lab: #e11d48"><span class="ss-card__name">sec-lab</span><span class="ss-card__tag">Every lab, attacked from outside.</span><span class="ss-card__sum">Coverage-guided fuzzing of the labs&#x27; parsers, differential tests between labs that read the same formats, and dudect timing and code-path checks on secret-handling code, with every finding fixed upstream</span></a>
</div>
<!-- labs:end -->

<p class="ss-footer-line">tested code, measured numbers, stated limits</p>
