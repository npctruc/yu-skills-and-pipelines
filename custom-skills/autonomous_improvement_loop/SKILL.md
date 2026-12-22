# Autonomous Improvement Loop

## Aim at the target, not the milestone

- Set the loop's goal as the final outcome the user wants, such as a perfect score, a working product or a standard of quality, and work toward that from the first round. Telling the loop to break the next milestone makes it stop at the milestone.

- Use milestones only as reporting and publishing checkpoints. When a checkpoint is crossed, report it and keep improving in the same round instead of treating it as the finish.

- Keep improving until the user says stop, the target is verifiably reached, or a blocker only the user can clear appears.

- Work inside the scope the user already authorised without asking for approval at every step. Batch the approvals that genuinely need the user into one prepared ask, since a loop that makes the user sit approving each step defeats the hands-free point of running it.

## Make each round different

- Give every round a different direction, surface or viewpoint from the rounds before it, and keep a short record of what each round covered. Repeating the same pass finds the same defects and misses the rest.

- Get critique from outside your own pass each round, from the reviewers or models the user set up, and rotate who or what perspective reviews. Send the concrete artifact, numbers or defect list, not a summary of how well it went.

- Never grade your own work with a score and report that as progress. Report what was checked, what changed and what the outside critique raised, with the measured numbers behind each claim.

- Implement the points the critique and your own evidence agree on, and record why you rejected the rest. Arguing a point away without testing it leaves it to surface again next round.

## Verify before claiming progress

- Measure every claimed improvement on the same benchmark, test set or checklist as the round before, and keep the raw numbers. A better feeling is not a better result, and a changed measuring stick hides regressions.

- Publish, commit or ship an improvement as soon as it verifies better than what it replaces, when the user has authorised that, instead of batching it behind later rounds.

- Report concrete status while the loop runs, naming the current step, how long it has been running and what remains. A vague status makes the user chase the loop instead of trusting it.

## Fit each round inside its time budget

- Plan each round against an internal deadline well inside the run budget, reserving the final slice for verification and checkpoint, and stop starting new work once most of the budget is spent. A round that returns a checkpointed partial result before the limit beats a fuller round the runtime kills mid step, and a benchmark, full test suite or render that cannot finish inside the budget leaves numbers nobody can act on.

- Checkpoint resumable state early and often, with the files changed, the numbers measured so far and the next step. A timeout should lose minutes of work, not the whole round, and the next round should resume from the checkpoint instead of redoing the pass.

- Compare like with like when a round only measured part of the benchmark or test set. Name the subset beside every number, and never present a subset result as beating or matching the full set baseline until the full set has run.

- Run one heavy measurement at a time across every loop sharing the machine, not only inside this one. Parallelise the light independent work freely, but serialise CPU heavy benchmarks, full test suites and renders, check load and competing heavy processes before starting, and record the load a measurement ran under. Numbers taken while other loops saturated the machine are invalid rather than a regression, so label them that way and rerun clean before pushing or rejecting the change.

- Shrink the next round after a timeout instead of repeating the same scope and hoping. Split the work, move the heavy measurement earlier or cut the direction list, since a round that timed out twice at the same size will time out a third time.

- Give each sub task its own timebox inside the round and cut it off at that box, recording what it did not finish as debt. One unbounded exploration, critique wait or benchmark must not consume the whole round and starve verification.

- Front load the steps the round cannot claim progress without, such as the outside critique request and the heavy measurement, into the first half of the budget. Work scheduled at the end is the work a timeout deletes.

- Keep an explicit debt list for critique, full suite runs and clean reruns a round could not finish, and repay the oldest debt before piling a new direction on top. A round with verification still owed is not a completed round, and the report says what is owed instead of rounding it up to done.

## Close the loop only when told

- When the user stops the loop, wrap up the lessons, standards and open defects into the place the next run will actually read, and say what is still unproven. A wrap up written mid loop freezes a standard that later rounds would have changed.

- Carry the user's corrections into the loop's standing instructions the moment they land, and stop any batch, render or run the correction supersedes. Finishing superseded work first is work the user already rejected.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep a small set of fixed probe cases that every round must pass, so a round that improves the average while breaking a known case is caught immediately.

- Alternate a building round with a purely critical round when defects keep surviving, since fresh criticism finds what continuous building stops seeing.
