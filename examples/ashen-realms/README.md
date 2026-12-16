# Ashen Realms · Recovering offline progress

When a player returns to an idle game after a long break, the game has to work out what happened while they were away. What happens if the player closes it halfway through that calculation?

I tested the Windows prototype against a frozen reference simulation. I checked the saved game and the random number generator together. A matching inventory alone could hide a change to the next encounter.

## Interruption test

1. I started a test save with 48 hours of offline progress to calculate, closed the game during the calculation and recorded the checkpoint.
2. I forced the second process to stop after two seconds. The checkpoint stayed intact, but a lock remained on disk.
3. I restarted the game. It recovered the lock and saved a total of 7 hours and 4 minutes of progress. The saved state matched the reference for that exact interval. The remaining time stayed available to process.

## Performance check

The [seven-day run](week.csv) took **83.273 seconds** for a single party. The final state matched the reference, but this build missed the 60-second target by 23.273 seconds. I kept the performance test open.

Each row records the time to simulate one day and the inventory and encounter totals at the end of that day. Sum the seconds column and read the last row for the final state. The measurements come from one Windows build in October 2026. Mobile performance remains untested.
