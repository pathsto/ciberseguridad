---
original: 3e893852e4bc
---
# The table first, the privileges later

**Help allowed: documentation** in parts 1 to 4: the class texts, §5.8 and `psql`’s help. It’s for looking up how something is written, not for being given the finished table. In part 5, **no help**. Everything is free and needs no account.

It’s 140 minutes in five parts. You can stop at the end of any part and carry on another day with what you saved under “To pick up again”.

**Don’t have the virtual machine?** Do parts 1, 2 and 5 in full. In parts 3 and 4, follow the “Without a virtual machine” box: you’ll predict and audit saved output.

## 1. Read “Privileges” (20 min)

Open [§5.8, “Privileges”](https://www.postgresql.org/docs/17/ddl-priv.html), in the PostgreSQL documentation. Read from the start to the definition of `DELETE`. Then find the paragraph that begins “PostgreSQL grants privileges on some types of objects to PUBLIC by default”. Answer in your own words and copy the sentence that supports it:

1. Who can use a newly created table?
2. Which right of the owner can’t be given or taken away on its own?
3. Why does almost any `UPDATE` also need `SELECT`?
4. Of the four actions in the first reading, which can be given per column and which can’t?
5. `PUBLIC` means “every role”. Does it receive anything on a new table? And on a new database?

If the page doesn’t open, use the first reading for questions 1 to 3 and note that the others were left pending.

**To pick up again:** save the five answers.

## 2. Who needs what (25 min)

On paper, with no computer. These are the rules of the fictional map library:

- **The owner** (`propietario`) builds the tables and can do everything on them. Nobody logs in with that role for everyday work.
- **The front desk program** (`aplicacion`) shows the map catalogue. It registers members, shows them with their phone number and corrects the name and the phone number. It records requests, shows them and corrects any of their data, including the status. It deletes nothing. For members it uses the table and not the view.
- **The monthly report** (`lectura`) reads the catalogue, the requests and the members’ names. It doesn’t see phone numbers or change anything.
- **The agent** (`agente`) reads the same as the report. It also records requests, giving only the map and the member. It doesn’t approve them, either when recording them or afterwards.
- `lectura` and `agente` reach the members only through the view `socios_sin_telefono`, which has `numero` and `nombre`.
- Nobody else receives privileges. Only the owner creates tables.

1. Complete the table with the actions each role has to be able to do. If it can’t do any, write “nothing”: an empty cell doesn’t say whether you thought about it.

| | `mapas` | `socios` | `socios_sin_telefono` | `pedidos` |
| --- | --- | --- | --- | --- |
| `propietario` | | | | |
| `aplicacion` | | | | |
| `lectura` | | | | |
| `agente` | | | | |

2. Choose **eight attempts** to test your table: three that have to work and five that have to fail. Include at least one for each role, and make one of the failing ones the agent’s when recording a request. For each, write the role, the statement and the code you expect.

**To pick up again:** save the table and the eight attempts.

## 3. Build the database and log in with each role (35 min)

On your virtual machine with Debian 13. Everything stays inside it: PostgreSQL only handles connections from the machine itself. If you already use it for something you care about, take a snapshot first.

1. Install PostgreSQL and prepare the lab from the root of your copy of the path:

   ```sh
   sudo apt install postgresql
   cd tramos/datos/labs/13-roles-y-permisos
   bash preparar.sh
   ```

   `preparar.sh` makes up a password for each role and leaves them in `trabajo/claves`, a file only your account can read.

   If the path isn’t on the virtual machine, first run `sudo apt install git` and `git clone https://github.com/pathsto/ciberseguridad.git`, and go into `ciberseguridad`.

2. Open `trabajo/roles.sql` and read it. Which role is going to own the database? Run it as superuser:

   ```sh
   sudo -u postgres psql -X -v ON_ERROR_STOP=1 < trabajo/roles.sql
   ```

   Your shell passes the file in with `<`: that way, the `postgres` user doesn’t need to be able to read your folder.

3. **Before running it**, write down what you expect from `psql -U agente -d mapoteca`. Compare with the error in the second reading. Does it show that the agent lacks a privilege?

4. Tell `psql` where to go and build the tables as `propietario`. `source` loads those settings only in the terminal where you run it: if you open another one, repeat it.

   ```sh
   source trabajo/entorno.sh
   psql -X -v ON_ERROR_STOP=1 -U propietario -f tablas.sql
   ```

5. Log in by hand once, with `psql -X -U lectura`. Type `SELECT session_user;`, then `SELECT * FROM mapas;` and then `\echo :SQLSTATE`. Leave with `\q`.

6. Predict the code of these attempts and run them. `intentar.sh` does the same as just now, opens a transaction and undoes it at the end:

   ```sh
   bash intentar.sh propietario "SELECT * FROM socios"
   bash intentar.sh aplicacion "SELECT * FROM socios"
   bash intentar.sh agente "SELECT * FROM pedidos"
   bash intentar.sh agente "SELECT * FROM pedido"
   ```

**If something doesn’t work:**

- `role "agente" already exists`: there was already a role with that name in your PostgreSQL, and the script stopped without creating anything. If it’s from an earlier go at this class, follow “To start over” in the lab’s `README.en.md`. If it’s from something else, don’t delete it: use another virtual machine or take the route without one.
- `Connection refused`: the server isn’t running. Look at `pg_lsclusters` and start it with `sudo systemctl start postgresql`.
- `Peer authentication failed`: you didn’t run `source trabajo/entorno.sh` in this terminal.
- `no password supplied` or `password authentication failed`: the passwords in `trabajo/claves` aren’t the ones `roles.sql` loaded. It usually happens if you made `trabajo/` again without deleting the roles first. Follow “To start over”.

> **Without a virtual machine.** Read `tablas.sql` and predict the code of the four attempts in point 6. Then open `salidas/1-sin-permisos.txt`, which has three similar attempts, and explain how the two errors differ.

**To pick up again:** save the output. The database stays built.

## 4. Give just that and test every row (35 min)

1. Open `trabajo/permisos.sql`. What it already has deletes the previous privileges: that way, what ends up given is only what the file says. Add the view and the `GRANT`s from your table in part 2. Run it as `propietario`:

   ```sh
   psql -X -v ON_ERROR_STOP=1 -1 -U propietario -f trabajo/permisos.sql
   ```

   With `-1` and `ON_ERROR_STOP=1`, if one line fails none is applied: read the error, fix it and run it again.

2. Run your eight attempts with `bash intentar.sh`. Next to each, write the code you expected and the one it gave. If they don’t match, decide what’s wrong: the privilege, the statement or your prediction.

3. Look at the privileges with `psql -X -U propietario -c '\dp'` and point out which line each cell of your table comes from.

4. Write down what you expect from `bash check.sh` and run it. It logs in with the four roles and tests every cell. If it says `MAL` (wrong), find the cell in your table before touching the file: the table may be what’s wrong.

5. Choose an attempt by the agent that gave `42501` and repeat it as superuser:

   ```sh
   sudo -u postgres psql -X -d mapoteca -c "BEGIN; <your statement>; ROLLBACK;"
   ```

   Write in one sentence what that result shows about the agent.

6. Give the agent too much, on purpose: add the line `GRANT INSERT ON pedidos TO agente;` at the end of `trabajo/permisos.sql`. Predict which attempt changes, run the file and `check.sh`. Then remove the line and leave it right.

> **Without a virtual machine.** Write the view and the `GRANT`s on paper. Compare with `salidas/2-permisos.txt`: it’s the `\dp` of a database with the privileges given correctly. Then open `salidas/4-con-permisos.txt`, cover the replies and predict the code of the twelve attempts. Point 5 is in `salidas/5-superusuario.txt`. For point 6, say which of the twelve would change and compare with `salidas/8-permiso-de-mas.txt`.

**To pick up again:** save `permisos.sql`, the eight attempts and the output of `check.sh`.

## 5. The radio club’s privileges (25 min)

**No help** and no virtual machine: it’s an audit of saved output. Fictional case.

An amateur radio club has the tables `equipos` (equipment), `operadores` (operators: `licencia`, `nombre`, `domicilio`, which is the home address) and `reservas` (bookings: `id`, `equipo`, `operador`, `confirmada`, which means confirmed), and the view `operadores_publicos`, with `licencia` and `nombre`. These are its rules:

- `tablero` is the screen at the entrance. It reads the equipment, the bookings and the operators’ names. It doesn’t see home addresses or change anything.
- `bot` is an agent. It reads equipment and bookings, and records unconfirmed bookings. It doesn’t confirm any and doesn’t reach the operators.
- `secretaria` (the secretary’s office) reads everything, and adds and corrects operators and bookings. It deletes nothing.

Whoever set up the privileges tested five things and wrote this:

> 1. The screen can’t see home addresses: I queried what it sees and they aren’t there.
> 2. The bot can’t leave a booking confirmed: I tried it and it gave 42501.
> 3. The secretary’s office can’t delete operators: I tried it and it deleted nothing.
> 4. The bot doesn’t reach the operators: I tried it and it gave an error.
> 5. The screen can’t delete bookings: I tried it and it gave 42501.

In `labs/13-roles-y-permisos/salidas/`, open `7-radio-intentos.txt`, with those five attempts in order, and `6-radio-permisos.txt`, with the `\dp`. Hand in:

- a verdict on each conclusion: whether the test supports it, and whether it’s true according to the privileges given;
- for each one left unproven, the attempt that was missing and the code you expect;
- the statements that fix the privileges that don’t follow the rules;
- something these two outputs don’t let you know.

**To pick up again:** save your verdict before opening the solution.

## When you finish

If you did parts 3 and 4, you can leave the database or delete it. `limpiar.sql` deletes the `mapoteca` database and the four roles, so read it before running it:

```sh
sudo -u postgres psql -X < limpiar.sql
```

> **Source:** part 1 follows [§5.8, “Privileges”](https://www.postgresql.org/docs/17/ddl-priv.html); `psql`’s options, from [its page](https://www.postgresql.org/docs/17/app-psql.html). Both are from the PostgreSQL 17 documentation, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Changes: our own questions. The cases, the tables and the programs are our own.
