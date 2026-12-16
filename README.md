# Water sort level design: solver, experiment and level pack

I played five levels of Magic Sort and noticed that the ones I found hard started with almost no free space. I built a solver to test that idea, then used it to design and playtest a six-level pack.

## 1. Teardown: Magic Sort, levels 73–77

| Level | My result | Free space at start | Mechanics |
|---|---|---|---|
| 73 | 1 attempt, ~2 min | 2 empty bottles | hidden layers, keys and locked crates, covered bottles, collector bottle |
| 74 | 4 attempts, needed an extra bottle (booster) | no empty bottle, only 2 collector bottles | locked crates, key, collector bottles |
| 75 | 1 attempt | 2 empty bottles | key and one locked crate |
| 76 | 1 attempt but many steps | 1 empty bottle, some half-full ones | hidden layers, covered bottles, keys and locked crates |
| 77 | 6 attempts with an extra bottle, then I gave up | almost none: one half-full bottle and a collector | 6 covered bottles, collector bottle |

- The levels go easy, hard, easy, medium, then a wall. The game even labels level 74 "Hard level" and triples the reward.
- Mechanics alone don't make a level hard: level 73 uses hidden layers, locks, covers and a collector bottle and was easy.
- Free space seemed to matter. This became my question.

## 2. The solver

`solver.py` tries every possible pour and reports:

- `min_pours`: the number of pours in the shortest solution or none if the level can't be solved
- `dead_end_ratio`: the share of positions from which the level can no longer be solved
- `first_move_traps`: the share of first pours that already lead to a dead end
- `free_slots`: the empty space at the start

It uses Magic Sort's rule: all touching layers of the top colour pour at once. I couldn't run the Magic Sort levels through it: they use hidden layers, locks and covers and I couldn't see the hidden colours. So I tested my ideas on a simpler version of the game, with the same pouring rule but no special mechanics.

## 3. Does less free space make a level harder?

I generated 100 random levels of 5 colours in three versions. Each version uses the same shuffled layers, split into bottles differently, so only the free space and the number of bottles change. I counted free slots rather than empty bottles, so I could also test half-full bottles, as in level 76. I used random levels so I couldn't pick ones that prove my point.

| Version | Free slots | Solvable | Dead-end ratio* |
|---|---|---|---|
| 2 empty bottles | 8 | 100% | 0.01 |
| Same space, spread over 4 bottles | 8 | 100% | 0.01 |
| 1 empty bottle | 4 | 23% | 0.35 |

\*Average over the solvable levels only. For 1 empty bottle, that is 23 of the 100 levels.

- Less free space makes levels much less forgiving, not longer: the median shortest solution stays at 14–15 pours. That's why I measure dead ends, not just length.
- With 8 free slots, both versions were easy, so this test can't tell whether the shape of the free space matters.

## 4. The level pack

Hand-made levels with little free space are often unsolvable and I can't check that by eye. So for each slot I generated hundreds of levels and let the solver keep those in a target range.

To choose between them, I built a simple browser version of the game with Claude. It showed the candidates for each slot next to the solver's numbers, so I could play them myself and see whether what the solver measures is also what a player feels. I picked one level per slot (`levels.py`). The page was a testing tool, so it isn't in this repo.

| # | Role | Colours | Free space | Dead-end ratio | First-move traps | My attempts |
|---|---|---|---|---|---|---|
| 1 | Intro | 3 | 2 empty bottles | 0.00 | 0.00 | 1 |
| 2 | Easy | 4 | 2 empty bottles | 0.00 | 0.00 | 1 |
| 3 | Step up | 4 | 1 empty bottle | 0.25 | 0.50 | 2 |
| 4 | Relief | 5 | 2 empty bottles | 0.09 | 0.00 | 1 |
| 5 | Hard | 5 | 1 empty bottle | 0.35 | 0.40 | 7 |
| 6 | Final | 6 | 1 empty bottle | 0.54 | 0.50 | 3 |


- Level 3 is the first level with one empty bottle, but on a small board, so players meet the tighter space before levels 5 and 6. I first planned it with 6 colours and 2 empty bottlesbut very few levels with those settings reached the target range (3 out of 300).
- For levels 1 and 2, I picked more mixed candidates: still easy but they feel like real puzzles.

## 5. What playtesting changed

- For the final slot, a candidate with a lower dead-end ratio (0.48) was much harder for me than the one I picked (0.54). Its opening was more dangerous: 4 of its 6 first pours were traps, against 3 of 6. So I added first-move traps. The three levels with no trap in the opening also had 2 empty bottles and I solved them first try, so I can't yet tell which of the two made the difference.
- While playing, I once got stuck in a loop: I could still pour, but I could no longer win and nothing told me. I added the solver's dead-end check to the test page so it warned me.
- Level 5 is still unexplained. It took me 7 attempts, more than either measure suggests. The pours that looked natural sometimes locked the level.

## 6. Weak spots and next steps

- All playtest results come from one player(me). I also played several candidates for each slot before picking one, so I already knew some of the patterns. So the results and my conclusions are hypotheses, not proven findings.

- The solver checks every move and every position the same way. People don't play like that: we can only keep a few moves in our short-term memory at once, so we plan only a few moves ahead and go for moves that look good right now, like finishing a colour. The solver doesn't know which moves stand out to a person. This may be why level 5 was harder for me than its numbers suggest.

- The experiment only uses 5 colours and bottles of 4 and none of the Magic Sort mechanics.

Next, I would add collector bottles, since the Magic Sort levels I found hardest used them. I would also measure which pours look natural and how often they are traps, give level 3 a safer opening and ask other people to play the pack.

## Files

`solver.py` (the solver), `test_solver.py` (checks on small levels), `levels.py` (the pack), `analysis.ipynb` (experiment and pack), `pack_curve.png` (the chart), `requirements.txt`.

To run: `pip install -r requirements.txt`, then `python test_solver.py`, then open `analysis.ipynb`.

Sources: Magic Sort by Grand Games, levels 73–77, played on mobile in December 2026.