---
original: 5968425dae16
---
# Roles and permissions in PostgreSQL

A small PostgreSQL database with four roles, for giving privileges and testing each one by logging in with that role. The cases are fictional.

You need a Linux virtual machine of your own, where you’re allowed to use `sudo`. It’s tested with Debian 13 and PostgreSQL 17. Everything stays inside that machine: PostgreSQL only handles local connections. Don’t run it on a server someone else uses or on one with data you care about: it creates roles and a database.

**Without a virtual machine**, the files in `salidas/` are enough for the route the practice gives. They’re what these same programs show.

## Prepare

From the root of your copy of the path:

```sh
sudo apt install postgresql
cd tramos/datos/labs/13-roles-y-permisos
bash preparar.sh
```

`preparar.sh` doesn’t touch PostgreSQL. It creates `trabajo/`, which isn’t uploaded to the repository:

- `roles.sql`: the four roles, each with a random password, and the `mapoteca` database;
- `claves`: those passwords, in the format `psql` knows how to read. Only your account can read it;
- `entorno.sh`: where to connect and where the passwords are;
- `permisos.sql`: the file you complete.

Then, once:

```sh
sudo -u postgres psql -X -v ON_ERROR_STOP=1 < trabajo/roles.sql
source trabajo/entorno.sh
psql -X -v ON_ERROR_STOP=1 -U propietario -f tablas.sql
```

If you open another terminal, repeat `source trabajo/entorno.sh`.

## Use

```sh
psql -X -U agente
bash intentar.sh agente "SELECT * FROM pedidos"
psql -X -v ON_ERROR_STOP=1 -1 -U propietario -f trabajo/permisos.sql
bash check.sh
```

- **`psql -X -U agente`** logs in by hand with that role. `\q` leaves. `-X` sets your personal configuration aside.
- **`intentar.sh`** logs in with a role, tries a statement, shows the code of the reply (`código`) and undoes whatever it changed.
- **The third line** applies your privileges. You can repeat it.
- **`check.sh`** logs in with the four roles and tests every cell of the table, the ones that have to work and the ones that have to fail. It says `bien` (fine) for each cell, or `MAL` (wrong) with the attempt that didn’t give what the rule asks for, and exits with 1. If it can’t log in with a role, it says so and exits with 2: that isn’t about the privileges.

`check.sh` has the solved table inside: write yours before reading it. It doesn’t check part 5.

## To start over

`limpiar.sql` deletes the `mapoteca` database and the roles `propietario`, `aplicacion`, `lectura` and `agente`. Read it first: if you use those names for something else in the same PostgreSQL, don’t run it. PostgreSQL doesn’t delete a role that owns something in another database.

```sh
sudo -u postgres psql -X < limpiar.sql
```

Then move `trabajo/` somewhere else and go back to “Prepare”. If you only want the tables as they were at the start, run `tablas.sql` again: it also deletes the view and the privileges, so apply `permisos.sql` afterwards.

## Maintenance

`bash probar.sh` sets up a temporary PostgreSQL with an ordinary user, does the practice, tests what the class claims and gives the checker good and bad answers. It compares the output with that in `salidas/` and with the pages. It listens only on `localhost`, on a random port, and deletes everything at the end. It needs the PostgreSQL server installed.

The `Dockerfile` is for the CI: it does the same on Debian 13, and also goes through the practice on the installation `apt` leaves, with `sudo` and without changing its configuration. You don’t need it to study.
