# La Percha Andariega: case sheet

**Everything is fictional:** the association, the people, the groups, the emails, the phone numbers, the passwords and the dates. This copy is for practising on your computer. Don’t publish it or connect it to a network.

## What it does

It is an association that lends costumes, for free, to theatre groups. It keeps the costumes in a store with an office, the premises. In season it makes about 15 loans a month. If a group loses its costumes at the last minute, it sometimes cancels the show.

## The five people

| Person | Account | What they do |
| --- | --- | --- |
| Olga | `olga` | Coordinates. Makes decisions about the association and authorises work on the systems. Looks at the report |
| Nadia | `nadia` | Loans. Accepts the requests that arrive through the website and answers the messages the agent can’t resolve |
| Teo | `teo` | Store. Records each handover and each return |
| Simón | `simon` | Systems, a few hours a week. Maintains the website, makes the day’s backup and has all the passwords and keys |
| Pilar | `pilar` | Treasury. Looks at the report to apply for grants |

Each group also has an account for a contact person. There are six groups: `lola` is the account for La Nube Prestada; `ramiro`, for Escalera Torcida; `ines`, for Medio Paraguas; `tomas`, for Bigote Prestado; `vera`, for Cuarta Butaca; and `hugo`, for Tres Faroles y Medio.

## What a loan looks like

1. A group requests a costume through the website, or sends a message.
2. Nadia accepts the website request. The agent handles the one in the message: it looks for the costume, enters the booking and sends a notice.
3. Teo hands over the costume and, when it comes back, records the return.

The rules are in `archivos/reglamento.txt`, in Spanish. They say: 1) costumes are lent at no cost to registered groups; 2) each group asks through the website or with a message, and Loans accepts website requests; 3) a costume is not lent to two groups on the same dates; 4) the store records the handover and the return; 5) a booking can be cancelled by the group that asked for it, or by Loans; 6) a group’s contact details are for coordinating its loans and nothing else.

## The systems

- **The website** (`web/`) runs on the computer at the premises. In your copy it listens only on `127.0.0.1`, the address a computer uses to talk to itself.
- **The database** (`base.db`) is a SQLite file. The website and the agent use it.
- **The agent** (`agente/`) reads messages, looks for costumes, enters and cancels bookings, and sends notices. At the association it uses a model from an outside supplier, which receives the text of each message over the internet. In your copy there is no model and no supplier: a fake model takes their place, a program that returns requests already written in a file, the script. Notices don’t go out: they are added to `agente/avisos.jsonl`.
- **The shared folder** (`archivos/`) is used by the team.
- **The backups** (`copias/`) are made by Simón at closing time each day.
- **The logs** (`registros/`) are five: sign-ins, website, agent, database and network.
- **`despliegue/`** shows how the website starts at the premises, and its network rules. In your copy it is only for reading.

`conexion.json`, `navegar.py`, `mirar.py` and `uso_normal.py` are tools for the exercise, not the association’s. So are the passwords in `conexion.json`.

## Words you’ll see in the copy

File names, commands, columns and screens are in Spanish in both versions of the project.

| In the copy | Meaning |
| --- | --- |
| `personas`, `grupos`, `prendas`, `mensajes`, `pedidos`, `prestamos`, `cambios` | people (accounts), groups, costumes, messages, requests, loans, changes |
| `pendiente`, `aceptado`, `cancelado` | pending, accepted, cancelled |
| `reservado`, `entregado`, `devuelto` | booked, handed over, returned |
| `pedir`, `aceptar`, `cancelar`, `entregar`, `devolver` | request, accept, cancel, hand over, return |
| `leer_mensaje`, `buscar_prenda`, `cargar_reserva`, `cancelar_reserva`, `enviar_aviso` | read message, look for costume, enter booking, cancel booking, send notice |
| `momento`, `actor`, `en_nombre_de`, `objeto`, `resultado`, `traza` | time, who acts, on whose behalf, what it acts on, result, trace identifier |
| `bien`, `mal`, `FALLA` | fine, wrong, fails |

## What is already authorised

Olga authorises whoever does this project to read, run, test and change **their own copy** of these files, on their computer, for as long as the project lasts. The authorisation is part of the case and doesn’t cover any other system, not even one that looks like it.

## What you need to know before you start

This version has **flaws planted on purpose**. They are in the code, the data and the configuration. They aren’t listed here: finding them is part of the work. In this phase it’s enough to write down what you see; nothing has to be fixed yet.

The case sheet doesn’t answer everything either. Whatever isn’t here or in the files, write it down as something that isn’t known.
