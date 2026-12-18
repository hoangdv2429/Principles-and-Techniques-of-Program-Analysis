## From a scenario to a reviewed test

A test can pass because it reproduces a defect. We therefore ask four questions before accepting a generated test. Reviewers retain authority over changes to the specification or the expected outcome.

**G1. Is the unit-test specification testable?** The advisory rule UTQ-01 flags cases whose steps and expected outcome share no content word with any normalized Then step in the scenario. A reviewer checks the flagged case against the requirement. A vocabulary mismatch alone never blocks generation.

**G2. Can the test run?** Static rules warn about framework and API misuse. The runner then executes the test on the unmodified program. A failed or indeterminate baseline blocks mutation testing because a subsequent failure could already be present.

**G3. What justifies the assertion?** A reviewer compares the expected value with the scenario. If a repair merely copies observed behavior, the reviewer flags it and refers any proposed requirement change for approval. The runner leaves this semantic decision to the reviewer.

**G4. Which faults escape detection?** The runner repeats the scenarios on sampled mutants. A surviving fraction above the configured threshold triggers a warning for review. An unknown outcome makes the assessment inconclusive.

The standalone V1.0 runner automates G2 and G4 for trusted Python projects. It snapshots `src/`, feature files, step definitions and the mutant manifest (`mutants.json`). The command-line core checks static rules and selects mutants using a fixed seed. The Behave adapter applies each patch to matching source bytes and separates scenario discovery from execution so the execution step starts from a fresh copy. It checks both copies for changes. Only an assertion originating in the test counts as a kill.

![V1.0 execution and offline review paths.](architecture.pdf)

For offline review, the core checks a supplied execution record against the input hashes, sample and policy. This check does not authenticate the operator. Both paths produce a reviewer report (`review.md`) and a machine-readable summary (`summary.json`). The benchmark experiment used a separate sandbox and allowed one repair per gate at G2 and G4. The standalone runner reports findings without generating repairs.
