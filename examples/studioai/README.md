# StudioAI · Reviewing project updates before syncing

I built a prototype that turns a project update into a proposed task change. A reviewer can inspect the source, apply the change locally and decide whether to send it to a connected workspace.

## A fictional production brief

The crew list already has one camera operator for Saturday. A new message asks for a second operator. An automatic rewrite could replace the original booking or mark both people as confirmed.

| Field | Before review | After approval |
|---|---|---|
| Task | Confirm shoot crew | Confirm shoot crew |
| First operator | Required | Still required |
| Second operator | No request | Needed on Saturday |
| Booking, availability and rate for the second operator | Unknown | Awaiting confirmation |

I tested the review screen with a prepared proposal and simulated external services. Applying the change updated the existing task. Import-only mode sent zero updates. Two-way sync sent one update to the simulated Asana service, and repeating the sync sent no duplicates.

## A status that worked in only one direction

I also tested whether a task could make a round trip through a simulated Notion database. The import could map the label `Not started` to the internal value `planned`. On the return trip, the [offline adapter check](status-check.csv) rejected `planned` and accepted `Not started`.

That result exposed a missing step. Before enabling writes, check that each internal status maps back to an allowed option in the destination. If a mapping is missing, keep the local change and ask the reviewer to choose a destination value.

The tests cover the application’s review and sync behaviour with fixed inputs. Live account integration and model accuracy need separate tests.
