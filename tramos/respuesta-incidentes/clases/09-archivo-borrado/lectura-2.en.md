---
original: 95deca1842d7
---
# Who uses those clusters today (8 min)

The entry says where the file started and how big it was. With that you can predict what will be recovered **before** opening anything.

## The sum

1. **How many clusters did it use?** The size divided by the size of the cluster, rounded up. A cluster isn't shared: if there is room left in the last one, it goes unused.
2. **Which ones were they?** From the first one, one after another. **This is an assumption.** A file can be in separate pieces, and when it was deleted the table that joined them was lost. With nothing else to go on, you assume they were in a row and write down that you assumed it.
3. **Who uses them today?** You look for the clusters of the files that are still visible. In a cluster that belongs to another file today, what was there before has been overwritten. At most, a remnant is left in the room that other file didn't fill.

## Three results

| Clusters it used | What to expect |
| --- | --- |
| All free | It may be complete |
| Some in use | At most, a part |
| All in use | Nothing, except perhaps a remnant in the room left over in a cluster |

**“Free” isn't “intact”.** It means that nobody uses it today. Another file may have used it and been deleted later too. That is why the first line says “may”.

## What the tool does when pieces are missing

**Sleuth Kit** is a set of programs for studying disk images. We use three:

- `fls` lists the names, deleted ones too, with an asterisk;
- `istat` shows the metadata of an entry;
- `icat` takes out the content.

With a file deleted from a FAT disk, `icat` doesn't know which its clusters were. It follows a fixed rule:

- If the first one is **free**, it takes that one and the next free ones until it reaches the size. **It skips the ones in use.**
- If the first one is **in use**, it returns that one alone, which already belongs to another file.

It gives no warning in either case. The first is the more misleading: if there is a cluster in use in the middle, `icat` makes up the size with others further on, which never belonged to that file. What comes out **has the exact size and pieces of something else**.

`istat` doesn't make it clear either. For a deleted file, the sectors it shows (the fixed pieces of the disk; a cluster has one or more) are the ones that rule picks today, not a memory of the ones it had.

## To complete

**Fictional case.** At a library there is a floppy disk with 512-byte clusters. The visible files use clusters 2 to 6 and 21. There are two deleted ones, a list of families and one of opening hours:

| Entry | Size | First cluster | Used, if they were in a row | In use today | What to expect |
| --- | --- | --- | --- | --- | --- |
| `_AMILIAS.TXT` | 1,500 | 10 | 10 to 12 | None | It may be complete |
| `_ORARIOS.TXT` | 1,800 | 19 | … | … | … |

Complete the second line on paper. Then add which clusters `icat` will read, and which of them didn't belong to that file. The answer is at the end of the practice solution.

> **Source:** that a file uses whole units and that free space can keep old data, from §§4.1.2 and 4.1.3 of [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), by NIST, public domain in the United States. Changes: paraphrase. That the clusters of a file may not be in a row, from [Tabla de asignación de archivos](https://es.wikipedia.org/wiki/Tabla_de_asignaci%C3%B3n_de_archivos), in Spanish, from Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). **Link only:** the rule of `icat`, from the function `fatfs_make_data_runs` in the [code of Sleuth Kit 4.12.1](https://github.com/sleuthkit/sleuthkit/blob/sleuthkit-4.12.1/tsk/fs/fatfs_meta.c). The library is our own.
