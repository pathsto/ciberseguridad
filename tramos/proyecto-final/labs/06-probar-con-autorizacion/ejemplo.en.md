---
original: 301992dd9a11
---
# A copied session stays open after “Salir” (sign out)

This is the finding from `test_sesion_despues_de_salir`, the fifth test, already written. It comes from the initial version, with number 27.

## 1. Condition

Whoever has another person’s cookie can go on using it after that person presses “Salir”. They need to have the cookie. The test doesn’t show any way of getting it: it copies it from its own browser.

## 2. Evidence

From `proyecto`, with `LAB` pointing to the phase 6 lab folder:

    python3 "$LAB/ronda.py" inicial --pruebas "$LAB/ejemplo.py" --solo test_sesion_despues_de_salir

- **Steps:** `nadia` signs in, her cookie is saved, she opens `/pedidos` (200), presses “Salir” and that browser is left out (303). Then the saved cookie is sent to `/pedidos`.
- **Expected:** 303, to `/ingresar`.
- **What came out:** 200, with the list of requests.

## 3. Effect

With Nadia’s session, every group’s requests can still be seen. The test opened that page and no other: accepting or cancelling with that cookie wasn’t tested.

## 4. Cause

The cookie is the username and a signature, always the same one (`web/sesiones.py`, `cookie_para`). The server doesn’t keep track of which sessions are open, so “Salir” can only ask the browser to delete its own.

## 5. Fix

`salir-cierra-la-sesion`, 4 hours: keep the open sessions on the server, with a random value for each one, and delete it on sign-out. It’s checked with the same test, which has to give `nada` (nothing), and with the ten normal-use tasks. In the meantime, changing the secret closes all the sessions at once.
