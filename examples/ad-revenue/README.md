# When a higher ad price earns less

[Try the simulator](https://merogith.github.io/Portfolio/examples/ad-revenue/) · [Download the four input rows](results.csv)

I built a browser simulation for a fictional puzzle game. A player can watch an ad to earn a hint. Would setting a minimum price of $8 per thousand impressions increase revenue?

| One day, 10,000 players per group | Floor off | $8 floor |
|---|---:|---:|
| Ad requests | 50,000 | 50,000 |
| Successful loads | 45,000 | 33,750 |
| Impressions | 36,000 | 27,000 |
| Revenue per 1,000 impressions | $10 | $12 |
| Revenue | $360 | $324 |
| Revenue per active player | $0.0360 | $0.0324 |

**I’d keep the floor off.** The higher price required 30,000 impressions just to break even. The test fell 3,000 short. Both groups displayed 80% of loaded ads, so I would start by investigating why fewer requests returned an ad in Germany.

Open **Floor test** and switch markets. Germany lost $40 and the US gained $4. One simulated cohort gives little evidence about future revenue or retention. A follow-up test would track purchases, longer-term retention and revenue per assigned player, including players who saw no ads.

The [HTML file](index.html) contains the model, interface and data. Open it locally in a browser to run it without an account or ad network.
