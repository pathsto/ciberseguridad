---
original: 05d0c5563974
---
# Fictional print shop: setting up a round

Use Linux or macOS with Bash, the usual Unix tools and `sha256sum` or `shasum`. From this folder, as a regular user:

```sh
bash preparar.sh
```

You do not need a connection. Four synthetic copies are created in `trabajo/copias/`, along with two records and a form. Do not use real accounts. Permissions are measured on your copies; the private folder and the fictional accounts avoid having to share them. If other people's data shows up or the folder is not the expected one, stop.

1. Go back to the practice. Save the four complete hashes in `trabajo/antes.txt` and `trabajo/despues.txt`, outside `copias/`. Compare them by name. Do not edit the CSVs, the records or the stamp. The checker expects only the four lists in `copias/`, with no symbolic links.
2. Write down your prediction and run `bash check.sh`. Correct within the same round. For another round, first move the whole `trabajo/` folder to a private place outside the repository.
3. To maintain the lab, `bash probar.sh` creates and solves a separate round in a temporary folder.

## Docker option

The initial build requires a connection. To work without a network afterwards, from this folder with a new working directory:

```sh
docker build -t pathsto-imprenta .
mkdir -m 700 trabajo
docker run --rm -it --network none --user "$(id -u):$(id -g)" -v "$PWD/trabajo:/imprenta/trabajo" pathsto-imprenta
```

With Docker without administrator privileges (rootless), leave out `--user "$(id -u):$(id -g)"`. Inside the container run `bash preparar.sh` and follow the same practice. When you leave with `exit`, the files stay in the local folder.
