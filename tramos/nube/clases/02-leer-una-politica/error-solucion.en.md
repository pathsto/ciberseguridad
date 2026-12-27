---
original: 0acddd2a7b93
---
# Solution: the plant nursery's report

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. A photo with no tag can be read.** `LeerFotos` matches. `NoBorradores` forbids if `estado` is **equal** to `borrador` (draft), and with no tag that condition is not met. **Written correctly:** “The website can read photos with no tag: only the ones marked as drafts are stopped”. **What it took:** asking what the condition gives when the value doesn't come.

```sh
python3 evaluar.py pedir vivero role/pagina s3:GetObject \
  vivero-ejemplo-fotos/rosal.jpg
```

```text
allowed: LeerFotos
```

**5. Bruno uploads and doesn't download.** `BrunoSube` allows only `s3:PutObject`, and no other line names him. Having uploaded a file gives no permission to read it. **Written correctly:** “Bruno can store photos in `vivero-ejemplo-fotos`, and can't read them”. **What it took:** reading the action, besides the name and the bucket.

```sh
python3 evaluar.py pedir vivero user/bruno s3:GetObject \
  vivero-ejemplo-fotos/rosal.jpg
```

```text
there is no permission: no line
```

**7. The website still couldn't.** `LaPaginaNo` is a `Deny` that names it, and it wins even if an `Allow` is added. **Written correctly:** “Even if tomorrow the website is given an `Allow` to read the salaries, `LaPaginaNo` still forbids it”. **What it took:** telling “it is forbidden” from “there is no permission”.

```sh
python3 evaluar.py pedir vivero role/pagina s3:GetObject \
  vivero-ejemplo-sueldos/2027-02.csv --con-permiso
```

```text
it is forbidden: LaPaginaNo
```

## The ones that hold up

- **1** resembles 2. `LeerFotos` matches, and `publicada` is not equal to `borrador`.
- **3:** `LeerFotos` ends in `fotos*`, with no slash, and `vivero-ejemplo-fotos-familia` starts the same. `NoBorradores` is only about `vivero-ejemplo-fotos/`. Surely nobody wanted this, but the statement says what the policies allow.
- **4:** the `Allow` in `SoloAdela` is on the bucket, and one is enough.
- **6:** `SoloAdela` allows reading and storing. Deleting isn't there. Careful: storing lets you overwrite a file with another of the same name. That is not deleting it, and for the data it can be just as bad.
- **8** resembles 7, and it is correct. Today Bruno lacks permission, and no `Deny` reaches him.
- **9:** without `LaPaginaNo` there isn't an `Allow` either: `LeerFotos` doesn't reach the salaries. It would still be rejected, but the rejection would be weaker: a new `Allow` would open it.

7 and 9 together explain what a `Deny` that seems unnecessary today is for.
