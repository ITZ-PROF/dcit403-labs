```mermaid
flowchart TD
    START --> classify
    START --> sentiment
    classify --> join
    sentiment --> join
    join -->|billing| billing
    join -->|network| network
    join -->|account| account
    join -->|other| other
    billing --> draft
    network --> draft
    account --> draft
    other --> draft
    draft --> check
    check -->|FAIL and revisions below 1| revise
    check -->|PASS or revision limit reached| END
    revise --> check
```
