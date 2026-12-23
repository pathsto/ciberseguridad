---
original: a69bef29407e
---
# Compare your reasoning

## Reference inventory: fictional workshop

This example assumes there is a single shop. A day without receiving orders causes a serious loss, but revealing all the addresses would put families in severe danger. The levels depend on those assumptions. C is confidentiality, I integrity and A availability.

| Asset and family | Location and recovery | C | I | A |
|---|---|---|---|---|
| Orders, information | Online record; copy from this morning on the computer and from yesterday on disk | Moderate: exposes purchases | Moderate: wrong orders would be prepared | Moderate: deliveries stop |
| Price list, information | Original on screen; current duplicate on paper | Not applicable: public | Moderate: sales at a loss | Low: the paper remains |
| Addresses, information | Notebook with no copy | High: exposes homes | High: puts the delivery rider in danger | Moderate: they have to be requested again |
| Costs, information | Local spreadsheet and duplicate on disk | Moderate: reveals margins | Moderate: wrong quotes | Low: it can wait |
| Email, account | Online; password and phone app | Moderate: exposes messages | High: fake payment notices could empty the till | Moderate: orders are lost |
| Booking calendar, account | Online; email or separate code | Moderate: exposes private schedules | Moderate: duplicate appointments | Low: there is a current printout |
| Phone, device | At the shop; the device is replaced, not the app | Moderate: exposes messages | Moderate: the local calendar becomes less reliable | Moderate: locks the email |
| Computer, device | Counter; spare device | Moderate: stores purchases | Moderate: could falsify orders | Low: the spare is used |
| Backup disk, device | Cupboard; new copy if the original remains | Moderate: exposes purchases | Moderate: wrong restore | Low: originals working |
| Internet connection, service | Shop; mobile data as alternative | Moderate: exposes usage habits | Moderate: improper configuration redirects queries | Low: there is an alternative |
| Assistant, service | Connection to the email; requires new authorization | Moderate: exposes messages | Moderate: a false summary changes orders | Low: it is read by hand |
| Customers' trust, reputation | Community; no automatic restore | Not applicable: public opinion | Moderate: fake reviews hurt sales | Low: if reviews cannot be seen, personal references remain |

## Dependencies and decision for the same fictional case

- Calendar → email **or** independent code. Online orders → email. Email → password **and** phone app. Assistant → email authorization.
- The email is a master key. In “the email lets you recover the calendar”, I expected to lose both accesses when crossing out the email. However, the independent code lets you recover the calendar. For the online orders there is no other path: the local copy does not give back access. There is no cycle in these arrows: none goes back to the starting point. I do not know any other way to rebuild the notebook.
- An email with misleading instructions could induce the assistant to send fake notices. To protect the integrity of communications, I would keep only reading of the folder needed and remove sending. I would check in the case's list of permissions that the action no longer appears. The risk that the summary is wrong remains.

## Evidence in the fictional workshop

- `sha256sum -c SHA256SUMS` (or `shasum -a 256 -c SHA256SUMS`) checks the hashes. A mismatch in a readable file, under the assumptions of the case, is evidence of a change, not of its author or of the altered field.
- To compare, if it were `costos.csv`, I would use `cat costos.csv` and `tar -xOzf copias/costos.tar.gz`. Replace both names with yours. If that copy fails, do not infer the previous value from the hash.
- `ls -l *.csv`: the CSV with `-rw-r--r--` allows extra reading in its mode. It does not prove actual disclosure.
- `tar -tzf copias/costos.tar.gz` and the equivalent for the other two copies let you find the one that cannot be listed. The availability problem affects the copy, not necessarily the original.

Before running `check.sh` I expected the three names to match, because I chose each one through a different piece of evidence. If it is confirmed, that does not identify the person responsible. If not, I would review which copies I tested and whether I transcribed the extensions correctly.

The names change with each draw. The automatic check does not evaluate your conclusions. See [sha256sum](https://man7.org/linux/man-pages/man1/sha256sum.1.html) for the hashes and [tar](https://man7.org/linux/man-pages/man1/tar.1.html) for extracting to standard output.
