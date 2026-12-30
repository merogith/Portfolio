# Leaguebound · Testing overtime rules

[Play the browser alpha](https://merogith.github.io/leaguebound/) · [Game repository](https://github.com/merogith/leaguebound)

I changed the overtime rules in a local auto-battler prototype to reduce drawn battles. I ran 100 full bot leagues under each version, starting both versions with the same 100 random seeds.

| Measure | Original rules | Revised rules |
|---|---:|---:|
| Battles | 11,652 | 11,665 |
| Drawn battles | 590 | 49 |
| Draw rate | 5.06% | 0.42% |
| Leagues reaching the 30-round limit | 35 | 38 |

**Draws fell in 99 of the 100 paired leagues.** The other pair tied. In the revised version, 41 battles still timed out and eight ended with a simultaneous knockout.

The change made individual fights more decisive. It did little for long leagues. More leagues reached the round limit, so I would investigate elimination pacing separately.

## Reproduce the comparison

The [CSV](leagues.csv) contains one row per starting seed. I counted a draw when the battle log had no winner. The two versions can produce different numbers of battles because earlier outcomes affect later rounds.

Run `python compare.py` from this folder. The script divides total draws by total battles and compares draw counts within pairs. These are local bot simulations from October 2026. A human playtest would answer a different question about how the pacing feels.
