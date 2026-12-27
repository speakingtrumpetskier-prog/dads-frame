# Writing a week

Add one entry per date to `days` in `content.json`, run `python3 check.py`, then commit and push. The frame picks it up within 20 minutes. Never remove the first week (Dec 25 to 31, 2026): it stands in if a date is missing. Leave every other past day in the file too: tapping the date on the frame shows the past week.

Write plainly, the way a person talks. Every fact, price and link has to be checked against its source the same day. No long dashes, no surnames, no addresses, no towns. Say what happened and why it is funny or useful, without jokes that need explaining.

Do not repeat a topic, reel, chess idea or fact that is already in `content.json`. If there is feedback, let it steer the choices: cheaper reels if he asked for cheaper, harder chess tips if he found them easy. The newest feedback counts most.

Friday is always in Luke's own words. Take the first line of `thoughts.txt`, use it as it is, and delete that line. If the file is empty, leave Friday out: the first week's thought stands in. Never make one up.

| Day | id | Show | What goes in |
|---|---|---|---|
| Mon | `mon` | Orangutan Alert | the latest embarrassing thing Trump did, from a solid news source. `h`, `p`, `btn`, `url` |
| Tue | `tue` | Fly Reel Deal | a real antique fly reel on sale that day. `h` maker and model, `p`, `price`, `from`, `url`, `photos` (links to the seller's own pictures) |
| Wed | `wed` | Chess Tip | `h`, `p`, `board`, `steps` |
| Thu | `thu` | Fake Fact of the Day | something everyone believes that is not true. `h` states it, `p` corrects it |
| Fri | `fri` | Thought of the Week | Luke's thought, question or insight, in his words, up to 90 letters. `h` only |
| Sat | `sat` | Bushcraft Bloviations | a topic from the Bushcraft USA forum. `h`, `p`, `btn`, `url` |
| Sun | `sun` | Big Stick Day | something true about Theodore Roosevelt. `h`, `p` |

Chess: `"board":{"white":"Kg1 Re1 f2","black":"Kg8 f7"}` and `"steps":[{"s":1.3},{"move":"e1e8","say":"The rook goes to the back row.","s":2.2},{"fall":"g8","say":"Checkmate.","s":3.4},{"reset":1}]`. `s` is seconds. One move per step.
