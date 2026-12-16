# Flows and state machines

Mermaid diagrams (GitHub renders them). Each diagram names the stories and screens it
covers. States and transitions here are the contract: code, tests and the BMAD
architecture document must match them. `[N]` = number still to decide
(`docs/product/open-decisions.md`).

## 1. Buyer journey

Screens: Main/HomeMobile → Search/SearchMobile → Book/BookMobile → Cart → Checkout/CheckoutMobile → OrderConfirm → Orders → OrderDetail → ReportProblem.

```mermaid
flowchart LR
    A[Home / lists / genres] --> B[Search + filters]
    A --> C[Book page]
    B --> C
    C -->|select offer| D[Selected copy: grade, ticked items, photos]
    D -->|Add to cart| G{Logged in?}
    G -- no --> L[Log in / sign up] --> D
    G -- yes --> E[Cart grouped by seller]
    C -->|heart| G2{Logged in?}
    G2 -- no --> L
    G2 -- yes --> LK[Liked books]
    E --> F[Checkout: address → shipping per seller → payment]
    F --> P{Payment result}
    P -- paid --> OC[Order confirmation\none order per seller]
    P -- failed / cancelled --> E
    OC --> O[My orders → order detail + tracking]
    O --> CD[Confirm delivery]
    O --> RP[Report a problem\nwithin 30 days of delivery]
```

## 2. Seller onboarding and shop status (5.x, 14.4–14.7)

```mermaid
stateDiagram-v2
    [*] --> Draft: Start selling (profile menu)
    Draft --> Pending: Step 6 submit (all required fields)
    Pending --> Approved: admin approves
    Pending --> NeedsInfo: admin asks for more information
    Pending --> Rejected: admin rejects (reason)
    NeedsInfo --> Pending: seller fixes and resubmits
    Approved --> InReview: KVK or BTW id changed
    InReview --> Approved: admin clears change
    InReview --> NeedsInfo: admin asks for more information
    Approved --> Suspended: admin suspends (reason)
    Suspended --> Approved: admin reinstates (reason)
    Rejected --> [*]

    note right of Draft: drafts of listings allowed
    note right of InReview: listings stay visible, payouts paused
    note right of Suspended: listings hidden, no new orders, open orders continue
```

## 3. Adding a copy: lookup chain (4.8, 6.3–6.6)

```mermaid
flowchart TD
    I[One input box] --> T{Input type}
    T -- ISBN-10/13 or barcode --> N[Normalise to ISBN-13]
    T -- text --> TS[Title search → choose edition] --> CF
    N --> H{In Boekkring DB?}
    H -- yes --> CF[Is this your book? confirm edition]
    H -- no --> X1{ISBNdb}
    X1 -- found --> SV[Save edition to Boekkring DB\nsource = isbndb] --> CF
    X1 -- not found / error --> X2{Google Books}
    X2 -- found --> SV2[Save, source = google] --> CF
    X2 -- not found --> X3{Open Library}
    X3 -- found --> SV3[Save, source = openlibrary] --> CF
    X3 -- not found --> MF[Manual form\ntitle + author required]
    MF --> DUP{ISBN given and exists?}
    DUP -- yes --> CF
    DUP -- no --> MB[Create edition\nadded_by_seller = true\nqueued for admin review] --> CK
    CF --> CK[Condition checklist → grade]
    CK --> PR[Price + net earnings, shipping, photos, storage ref]
    PR --> PUB{Shop approved?}
    PUB -- yes --> ACT[Listing active]
    PUB -- no --> DR[Saved as draft]
```

## 4. Grading (6.2): see `algorithms.md` §1 for the exact rules

```mermaid
flowchart TD
    S[Ticked items + format + rule version] --> NV{No visible flaws ticked?}
    NV -- yes --> LN[Like New]
    NV -- no --> E{Any item ticked?}
    E -- no --> INC[Incomplete: cannot publish]
    E -- yes --> W[Grade = worst ticked item\nignore dust jacket unless hardcover]
    W --> C3{3 or more items ticked?}
    C3 -- yes --> D[Drop one level, floor Acceptable]
    C3 -- no --> R[Result]
    D --> R
```

## 5. Listing status (4.12, 6.15–6.18, 14.10)

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Active: publish (shop approved, grade, price, shipping)
    Active --> Paused: seller pauses
    Paused --> Active: seller resumes
    Active --> Reserved: buyer starts payment
    Reserved --> Active: payment failed or 15 min timeout
    Reserved --> Sold: payment confirmed (webhook)
    Draft --> Deleted: seller deletes
    Paused --> Deleted: seller deletes
    Active --> Removed: admin removes (reason)
    Paused --> Removed: admin removes (reason)
    Sold --> [*]
```

## 6. Order status (11.1)

```mermaid
stateDiagram-v2
    [*] --> AwaitingPayment
    AwaitingPayment --> Paid: provider webhook paid
    AwaitingPayment --> Cancelled: payment failed / expired
    Paid --> Shipped: seller adds tracking
    Shipped --> Delivered: buyer confirms OR [N] days after shipping
    Delivered --> Completed: 30 days after delivery, no open dispute
    Delivered --> Disputed: buyer reports a problem (≤ 30 days)
    Shipped --> Disputed: not received
    Disputed --> Completed: admin rejects report
    Disputed --> PartiallyRefunded: admin partial refund
    Disputed --> Refunded: admin full refund
    PartiallyRefunded --> Completed
    Refunded --> [*]
    Completed --> [*]
```

Order cancellation by buyer or seller before shipping is an **open decision** (#11).

## 7. Payment, commission and payout (10.7–10.11, 13.x)

```mermaid
sequenceDiagram
    actor B as Buyer
    participant H as Boekkring
    participant P as Payment provider
    actor S as Seller
    B->>H: Checkout (cart with 2 sellers)
    H->>H: Create 2 orders, store commission rate, reserve copies (15 min)
    H->>P: Create payment (total)
    P-->>B: iDEAL / card page
    B->>P: Pays
    P-->>H: Webhook: paid (signed, idempotent)
    H->>H: Orders → Paid, copies → Sold, ledger entries
    H-->>S: Email: new order to ship
    S->>H: Mark shipped + tracking
    H-->>B: Email: shipped + tracking link
    B->>H: Confirm delivery (or auto after [N] days)
    Note over H: Payout hold: 30 days after delivery
    H->>H: Nightly: eligible = delivered + 30d and no open dispute
    H->>P: Payout net amount to seller's verified account
    P-->>S: Money arrives
```

## 8. Problem report and dispute (12.x)

```mermaid
stateDiagram-v2
    [*] --> Open: buyer reports (photos, claimed checklist items)
    Open --> SellerReplied: seller replies within [N] days
    Open --> AwaitingDecision: no reply in time
    SellerReplied --> Resolved: buyer accepts seller's solution
    SellerReplied --> AwaitingDecision: buyer asks Boekkring to decide
    AwaitingDecision --> Decided: admin decides full / partial / reject (reason, logged)
    Decided --> [*]
    Resolved --> [*]
    note right of Open: seller payout for the order on hold
```

## 9. Home lists: curated → automatic (7.3–7.11)

```mermaid
flowchart LR
    S{List source} -- manual --> M[Admin picks + order]
    S -- imported --> I[Weekly import from public bestseller lists → matched editions]
    S -- automatic --> A[Computed from Boekkring data]
    M & I --> T{Completed orders ≥ threshold?}
    T -- yes --> A
    T -- no --> K[Keep current source]
```

## 10. How a story is built (team process)

```mermaid
flowchart TD
    R[Story ready-for-dev\nPO accepted] --> ST[start-story.sh: pull main, read changes, branch]
    ST --> KO[Kickoff in story file\nquestions in issue]
    KO --> OK{PO/TL confirmed?}
    OK -- no --> KO
    OK -- yes --> TW[TEST tool: acceptance + browser tests, test plan\ntest-lock.sh lock]
    TW --> IM[KOD tool: code until tests pass\ncannot touch tests]
    IM --> TT[TEST tool: all tests + browser test at 6 viewports\nscreenshots + report.md]
    TT --> PASS{Result PASS?}
    PASS -- no --> IM
    PASS -- yes --> V[verify-story.sh --tester X]
    V --> CM[git commit\nhooks add AI-Impl, AI-Test, Verified-Tree]
    CM --> PRQ[Push + PR]
    PRQ --> CI{CI: re-run tests, trailers,\nevidence, kickoff}
    CI -- fail --> IM
    CI -- pass --> RV{Human review}
    RV -- changes --> IM
    RV -- approve --> MG[Squash merge → staging → sprint-status sync]
```
