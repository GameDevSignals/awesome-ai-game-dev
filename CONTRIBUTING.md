# Contributing

Open a pull request with a primary repository or official project page, one sentence describing the game-development use case and one test a developer can reproduce. Edit the row in catalog.json and run the README builder.

    python3 scripts/build.py
    python3 scripts/build.py --check

For an actual benchmark, include the exact versions, input rights, seed, output dimensions, cold-start time, warm execution time, number of attempts and a failure example when available. Record which parts you tested personally. Keep confidential assets and credentials out of the submission.

Disclose authorship, employment, sponsorship and affiliate relationships. Maintainers submitting their own work must meet the same inclusion and evidence criteria. Entries are grouped by task. Payment cannot buy a listing or placement.

## Research papers

Choose the topic a developer would visit to solve the problem. Add the paper to `papers/catalog.json` with its original title, authors, first posting or publication year, and a primary source. Pin the arXiv revision when available. A companion link may point to the authors' project, code, poster or publisher.

Explain which part of the work is worth reading and describe a small test with an observable outcome. Identify limits that change how a developer would use the result, such as a human-only matting dataset or an evaluation on a small number of sprite triplets. Label author-reported results and include a run record for independent replications. Link related work in a reading path when the connection helps someone choose what to read next.

Run the two commands above to regenerate and check the research guide together with the tool directory.
