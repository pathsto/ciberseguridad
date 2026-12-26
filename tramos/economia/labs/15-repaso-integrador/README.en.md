---
original: 7fbeec09b430
---
# The request for the agent: three figures that change

The lab for class 15 of Economics and organisations. It draws at random three figures from the practice’s fictional case (the agent’s price, its maintenance hours and the probability of an incident per month) and checks the totals you worked out with them. You need Python 3.8 or newer. There’s no need for `sudo`, a connection or installing anything. All the amounts are made up.

Do parts 1 to 3 of the practice first: you’ll use the corrected sheet.

1. `python3 pedido.py sortear` shows the three figures and creates `trabajo/respuestas.txt`. With a number at the end, like `python3 pedido.py sortear 7`, it always repeats the same draw.
2. Open `trabajo/respuestas.txt` with a text editor. In each case write your `prediccion` (prediction) before calculating: `reglas` for adjusting the rules or `agente` for the agent. `rules` and `agent` work too.
3. Calculate in your sheet and fill in `reglas` and `agente`, the totals over 24 months, and `gana`, the option that costs less.
4. `python3 pedido.py revisar` checks them. `sh check.sh` works too.

Don’t read `pedido.py` or `probar.py` before finishing: the calculations are inside.

The totals can be written as `45840`, `45 840`, `45.840` or `45,840`, with or without decimals. A difference of up to 1 is accepted for rounding. The agent is calculated with half the probability, as in the corrected sheet. A prediction that doesn’t match doesn’t count as a failure. The checker doesn’t look at the six flaws in the request or at your explanations.

The program writes in Spanish: `bien` is right and `FALLA`, fails. `precio` is the price, `horas` the hours, `frecuencia` the probability and `todos` all three.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn’t there, install it from [python.org](https://www.python.org/downloads/) or use on paper the figures given in the practice |
| `can't open file` | The terminal is in another folder. Go into `labs/15-repaso-integrador` with `cd` |
| `Ya hay un sorteo en trabajo/` (there’s already a draw) | Go on with that one, or move the `trabajo` folder somewhere else and draw again |
| `no es el total con ese dato` (not the total with that figure) in only one case | Look at whether you went back to the original values before putting in that change |
| `no es el total con ese dato` in all of them | Check the corrected sheet: with the original data it has to give 45,840 and 47,000 |
| `con los totales correctos gana la otra` (with the right totals, the other one wins) | Look first at that case’s totals. If they’re right, the one that costs less wins |
| Only `frecuencia.agente` and `todos.agente` fail | The agent’s probability is half the new one: `=B5/2` in B10 |

Maintenance: `sh probar.sh` tests the draw, checks that the checker accepts correct answers written in several ways and rejects the ones that don’t comply, and redoes the calculations of the sheet published in the class. `sh preparar.sh` is the same as `sortear`.
