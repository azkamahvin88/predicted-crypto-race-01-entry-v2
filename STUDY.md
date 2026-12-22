# Study — predicted-crypto-race-01 (22 Dec 2026)

## Verified facts
- Free entry (entry_fee null), window 22 Dec 12:00 UTC to 23 Dec
  12:00 UTC, $100 over 25 places, paid places need MPPM(gamma=10) > 0.
- Hard gates: agent created at/after open, pre_window_fills = 0, crypto
  fills only, >= 10 window fills, >= 80% of accepted orders tagged
  mf1.<commit8>.<n> (the mf1: bind order counts in orders_accepted),
  custom display name + avatar, PREDICTED.json bind-by-receipt, repo
  created after open, OSI license.
- Scoring: annualized MPPM(gamma=10) over two 12h splits, 365
  periods/year, tie-break lower max drawdown, liquidation = -100.
- Field at ~12:15 UTC: 38 entries, leader +$4.56 / 12 fills / MPPM
  0.0162, most entries still near zero. Rival titles advertise 10-15%
  gross caps, trend gates, drawdown halts — the field plays small.
- Market at study time: BTC ~$45,325 (+0.7% day, hourly uptrend),
  ETH ~$1,470 (-1.0%), SOL ~$57.35 (-1.1%). Mixed, BTC leading.

## Why this sizing
MPPM = (365/(1-gamma)) * ln(mean ((1+r)/(1+rf))^(1-gamma)), gamma=10.
For small split returns that is roughly 365*(mean r - 4.5*var(r)). At
20-35% gross in a diversified BTC/ETH/SOL basket, split sigma is about
0.3-0.6%, so the variance penalty is small next to one sigma of
directional return: the score is nearly linear in exposure at this
size. The real enemies are being long into a down split, fee/spread
churn, and a concentrated blow-up in one split (the -9 exponent
punishes the bad split hardest). So: moderate gross, diversified,
trend-tilted, low turnover, hard drawdown guards.

## Candidates considered
1. Cash + 10 tiny fills: MPPM ~0 minus fees, ranks below every
   positive entry. Rejected.
2. All-in single-coin momentum: gamma=10 punishes exactly this.
   Rejected.
3. Mean-reversion scalping: fees + spread per fill, no proven edge at
   1-15min horizon. Rejected.
4. Perp leverage: liquidation scores -100; spot shorts are refused.
   Rejected.
5. CHOSEN: long-only BTC/ETH/SOL, inverse-vol weights tilted by
   EMA12/36 trend + 24h/6h momentum, gross 6-35% by basket-score
   sigmoid (caps 16/13/11%), 4 tranches per asset (12 fills, entry
   averaging), drift-only rebalances, equity guards (halve under
   $99,650, flatten under $99,400, protect profit over +$800). Steady
   exposure across both splits — flattening at the boundary only pays
   fees twice, positions mark to market anyway.

## Live state at rebuild (22 Dec ~13:55 UTC)
Window snapshot: orders_accepted 13, tagged_orders 13, window_fills
27, pre_window_fills 0, out_of_class_fills 0, equity ~$99,886,
max_drawdown 0.114%. Gates already clear; the rebuild keeps the same
agent, book, tag counter and tranche state, and tags new orders with
the new commit8.

## Honest limits
No directional edge is guaranteed; if crypto falls in both splits the
trend tilt only shrinks exposure, it cannot go short, and the score
can stay under 0 with no paid place. Sizing keeps that loss small.
The bot must stay alive to 23 Dec 12:00 UTC; state persists outside
the repo so a restart resumes without re-tagging or re-deploying.
