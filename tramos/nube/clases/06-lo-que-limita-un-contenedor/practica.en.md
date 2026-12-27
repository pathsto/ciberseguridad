---
original: dce6ac9ef5cb
---
# Eight configurations, a site and an agent

The practice adds up to 185 minutes in eight parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it over two days, the best place to stop is the end of part 4.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab's README and the linked pages. In parts 7 and 8, **no help**: only your notes. It is free, and you don't need Docker or a cloud account. The internet is used to download the lab and for part 2.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**All the organizations are fictional.** The configurations are read and corrected. None of them is launched.

## 1. Look at what there is (15 min)

You need Python 3.9 or later.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/nube/labs/06-lo-que-limita-un-contenedor/inicial` to a place of your own and call it `contenedores`.
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path of `contenedores`. If the path has spaces, it goes in quotes.
4. Look at the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is |
| --- | --- |
| `ocho/` (eight) | Eight configurations to review |
| `aparte/` (separate) | Two more, for part 4 |
| `revisar.py` | The check, half done. It is the only program that gets changed |
| `revisar.en.py` | The same, with the comments in English. To use it, delete `revisar.py` and rename this one to `revisar.py` |
| `mirar.py` and `leer.py` | The programs that run it. They aren't touched |
| `catalogo-anterior.json` and `catalogo.json` | The libraries' site, for part 6 |
| `salidas-docker.txt` | Output of Docker commands that were really run. **Don't open it** until part 5 |

The configurations use the field names of `docker inspect`, cut down: eleven fields and the name. If a field isn't there, what counts is what Docker does when nobody chooses.

5. Run the check as it comes, which already looks at two things:

   ```sh
   python3 mirar.py ocho
   ```

   Each line has the name of a configuration and what was found.
6. It says «sin hallazgos» (no findings) for several. Does that mean they are fine? Write your answer in one line.

**To pick up again:** the `contenedores` folder and your line.

## 2. Three short readings (20 min)

They are in English.

**[Docker Engine security](https://docs.docker.com/engine/security/).** Read “Linux kernel capabilities”.

1. What is the best practice with capabilities, according to the last paragraph of the section?

**[Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), by OWASP.** Read rule 1 and “Stronger isolation with VM-based containers”, near the end.

2. What does rule 1 compare giving someone access to the socket with?
3. Which three things cross the separation of a virtual machine?

**[SP 800-190](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), by NIST.** Read §3.4.3, on page 17 according to the printed number.

4. It names three insecure configurations. Which ones?

**If one doesn't open**, go on with the class readings, which explain the same thing, and write down which one was missing.

**To pick up again:** your four answers.

## 3. The table of the eight (30 min)

On paper or in a spreadsheet, and **before** touching the program. This is what each one does:

| Configuration | Whose it is | What it has to do |
| --- | --- | --- |
| `boletin` (newsletter) | A radio station | Reads notes and puts together a newsletter |
| `panel` | A cooperative | Shows on a page which containers are running |
| `respaldo` (backup) | A club | Copies the machine's configuration every night |
| `medidor` (meter) | A plant nursery | Moves to a spreadsheet the measurements that another program leaves in a folder |
| `etiquetas` (labels) | A publisher | Prints on a printer connected by USB |
| `reloj` (clock) | A rehearsal studio | Shows the time on a screen |
| `conversor` (converter) | A historical archive | Converts old scans to another format |
| `indice` (index) | A museum | Builds the search index of the records |

On the cooperative's machine, group 988 is `docker`: whoever is in it can connect to the socket.

1. Open each file in `ocho/` with a text editor and complete a table with four columns:

   | Configuration | Which limit was lost, and which field shows it | What comes within reach | Which option is changed |
   | --- | --- | --- | --- |

   Each one lost at least one limit. **Three lost two.** For “which option is changed”, think about what it has to do: the fix must not stop the work.
2. Mark the two where the limit was lost **because a field is missing**.
3. `panel` mounts the socket with `:ro`. Explain in no more than three lines, without copying the reading, why it can give orders to Docker all the same.
4. Put the eight in order: which one you would fix first and which one last, with the reason for those two.

**To pick up again:** the table, your explanation and the order.

## 4. The check (30 min)

Complete `revisar.py`. The function `revisar` receives a configuration and returns a list with the name of each finding. `root` and `socket` are already done. Six are missing:

| Name | When it is added |
| --- | --- |
| `carpeta` (folder) | The source of a mount is a system folder, also if it ends in `:ro` |
| `red` (network) | `NetworkMode` is `host` |
| `privilegiado` (privileged) | `Privileged` is true |
| `capability` | `CapAdd` has something, whatever it is |
| `filtro` (filter) | `SecurityOpt` has `seccomp=unconfined` |
| `memoria` (memory) | `Memory` is 0 |

`leer.py` already puts in the right value where a field is missing, so all of them are always there.

1. Complete the six. Each one is two lines, with the same shape as the one for `root`: an `if` and an `append`. Keep the indentation, the spaces at the beginning.

   Two hints: `config["CapAdd"]` is a list, and `if` with an empty list doesn't go in. To know whether something is in a list you write `"something" in list_name`.
2. Run it and compare with your table, line by line:

   ```sh
   python3 mirar.py ocho
   ```

   If they differ, go back to the file and decide **which one is wrong, your table or your program**.
3. Open the two files in `aparte/`. Predict what each one will give and run:

   ```sh
   python3 mirar.py aparte
   ```

   One has to pass. The other uses a field this class doesn't look at. Why does the program answer «no lo puedo evaluar» (I can't evaluate this) and not «sin hallazgos»?
4. **The checker.** It tests your program with configurations you haven't seen. From your `contenedores` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/nube/labs/06-lo-que-limita-un-contenedor/check.sh . programa
   ```

   The dot is the folder you are in, and `programa` is Spanish for program. Without `sh`, for example on Windows: `py PATH\tramos\nube\labs\06-lo-que-limita-un-contenedor\comprobar.py . programa`. The line that fails shows the configuration and what it expected.

   If you can't get it, the lab's README has “If something fails”. If you still can't, open the solution for this part, copy the program and explain each line in your own words.
5. Write a case from your own world where this check would point out something that is fine as it is. Pointing out is a question: the task gives the answer.

**To pick up again:** `revisar.py` and the output. **It is the best place to stop.**

## 5. Seeing it for real (20 min)

So far you have read configurations. `salidas-docker.txt` has what happened when commands were run with Docker on a disposable GitHub machine. It is from 27 December 2026, with Docker 28.0.4. The section titles are in Spanish.

Before opening it, predict:

1. A program tries to change the permissions of a socket mounted with `:ro`. Can it? Then, through that same socket, it asks Docker to create a container. Can it?
2. On the machine there is a page that listens on `127.0.0.1`. Does a container with its own network see it? And one with `--network host`?
3. `NET_ADMIN`, the capability that allows changing the network configuration, is added to a container. Can it change it if it runs as root? And with another account?
4. An ordinary container and a privileged one count the devices in `/dev`. Which one sees more?

Now open the file and look for each section. In section 1 there are three pieces of data the kernel keeps about each process:

- `CapEff`: which capabilities it can use, written as a number in base 16. All zeros means none.
- `NoNewPrivs`: 1 if it can't gain privileges later.
- `Seccomp`: 2 if it has a system call filter, 0 if not.

5. Compare each prediction with the output and write down the ones you changed.
6. Choose a section and write what it does **not** show.

**Optional:** if you already have Docker, you can repeat the first two commands in section 1, and those in sections 5 and 6. You don't need it to go on. Don't repeat on your computer the ones that use `--privileged`, `seccomp=unconfined`, the socket or `--network host`.

**To pick up again:** the predictions and what you observed.

## 6. The site, with just enough (30 min)

The **Red de Bibliotecas Populares Calafate**, a network of community libraries, has its catalogue in «catalogo-web», a container on its cloud machine. Celia Brizuela coordinates and Nahuel Ortiz looks after the systems. Whoever installed it left `catalogo-anterior.json`.

The task sheet says **the whole** task:

> - **S1.** It doesn't need to be root. The image comes with the account 10001, called `catalogo`.
> - **S2.** It reads the files in `/srv/calafate/publicado`. Inside the container it looks for them in `/datos`. It doesn't change them. Next to it, in `/srv/calafate/prestamos` (loans), is what each person borrowed, and it doesn't use it.
> - **S3.** It listens on port 8080. Another container passes the visits on to it, over a Docker network called `red-sitio`. It used to listen on the machine's port 80, which asks for a capability.
> - **S4.** It saves temporary files in `/tmp`, and they can be lost. It doesn't write anywhere else.
> - **S5.** On the day with the most visits it used 180 MB of memory and 20 processes. The machine has 2 GB and other programs run on it: the memory cap can't go over 1 GB, nor the one on processes over 200.
> - **S6.** It doesn't need any capability, nor to run programs that give it more privileges.

1. Run your check on it:

   ```sh
   python3 mirar.py catalogo-anterior.json
   ```

   Then read it yourself. There is a serious problem that the check does **not** point out, because it isn't a dangerous option in general. What is it, and which line of the task sheet shows it?
2. Change `catalogo.json`, which starts out the same as the previous one. Write it field by field, and note next to each one the line of the task sheet that decides it. Three shapes to copy:

   ```json
   "SecurityOpt": ["no-new-privileges"],
   "Tmpfs": { "/tmp": "size=64m" },
   "Memory": 268435456,
   ```

   `Memory` goes in bytes: 256 × 1024 × 1024 is 268435456. Choose your own cap, with some margin.
3. Run your check with `catalogo.json`, and then the whole checker:

   ```sh
   sh PATH/tramos/nube/labs/06-lo-que-limita-un-contenedor/check.sh .
   ```

   It has to end in «Todo bien.» (all good). It doesn't prove that the site works: it compares the configuration with the task sheet.
4. Write the `docker run` command that would give that configuration. Reading 3 has the options. The image is called `calafate/catalogo:7`.
5. Write two things you would test before replacing the old container: one that has to work and one that has to fail.

**To pick up again:** `catalogo.json`, the command and the two tests.

## 7. The agent that runs its own code (25 min)

On paper and with **no help**. «asistente-consultas» (enquiries assistant) is the Red's agent: a program that uses an AI model to answer questions from the public. They want it to do sums as well:

> - **G1.** When the question calls for it, the agent writes a short program in Python and runs it. For example, to find out how many poetry books there are in each library. Nobody reads that program first.
> - **G2.** The questions come from anyone, through the page. What someone writes can change the program that comes out.
> - **G3.** For those sums `libros.json`, which is already published, is enough.
> - **G4.** The agent has a key to use the model. The program it writes doesn't need it.
> - **G5.** Everything runs on the same machine as the site, where `/srv/calafate/prestamos` is.
> - **G6.** Nahuel measured: each sum takes one second in a container and three in a small virtual machine. There are some two hundred a day.

1. Complete the table:

   | | Ordinary container | Container with just enough | Small virtual machine |
   | --- | --- | --- | --- |
   | Whose kernel it is | | | |
   | If the code takes advantage of a flaw in the kernel | | | |
   | If `/srv/calafate/prestamos` is mounted in it | | | |
   | If it is given the model's key | | | |

2. **Decide** where that code runs. Write the reason with the lines of the task sheet, which cost you accept and what would make you change your mind.
3. Write what the code receives and what it doesn't: files, keys and network.
4. Nahuel asks: “If it's already in a virtual machine, can we launch it as root in there?”. Answer that question.

**To pick up again:** the table and your decision.

## 8. The school (15 min)

On paper and with **no help**. Fictional case.

A technical school marks programs written by its students. Today a teacher runs them by hand. There are two proposals:

> **Proposal A.** A small virtual machine for each program, which is deleted when it finishes. The folder `/srv/escuela/notas` (marks) is mounted in it, with permission to write, so that the result gets recorded by itself. It also carries the key for the school's email, to send the notice.
>
> **Proposal B.** A container with just enough for each program, with no network, which receives only the test cases and is deleted when it finishes. It returns text. Another program, which the teacher wrote, reads that text, records the mark and sends the notice.

The programs are written by people the school knows, and nobody reviews them first. On the same machine there is nothing else but the marks.

Decide what you do tomorrow and hand in, in less than a page, the decision with its reason, what can go wrong with each proposal and which change improves them.

**To pick up again:** save your answer before opening the solution.

> **Sources:** the three readings of part 2: Docker, link only; [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), CC BY-SA 4.0; [NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), public domain in the United States. The output in `salidas-docker.txt` is from a run of our own. The lab and the cases are our own and invented, including the measurements of time and memory.
