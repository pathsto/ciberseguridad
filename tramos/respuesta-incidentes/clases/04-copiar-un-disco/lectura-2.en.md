---
original: 0d5f23cd6e06
---
# Read-only isn't always read-only (8 min)

You have the copy. To see its files you have to **mount** it: tell Linux to show what is inside it as a folder. That is where a trap appears.

## What was left half done

**ext4** is a filesystem: the way in which many Linux systems, Debian among them, organise a disk. Before changing names, sizes or folders, ext4 notes the change in a separate area of the same disk, called the ***journal***. Then it moves it to its place.

It isn't the system log, which in Debian is also called the *journal*. They are two different things with the same name.

If the power is cut in between, the change is noted but not moved. The next time someone mounts that disk, ext4 completes it. That keeps the disk from being left with half-written data. For whoever is collecting evidence it is a problem: **completing is writing**.

## Two locks

There are two places where you can say “don't write”:

1. **The `ro` option of `mount`**, for read-only. It stops you and your programs from changing files. It doesn't stop ext4 from completing what is pending.
2. **The device.** It is what Linux uses to read and write a disk. If it is read-only, nobody writes, and neither does ext4.

An image is a file, so something has to show it as if it were a disk. That is a **loop device**, with a name like `/dev/loop0`. The `losetup` command sets it up, and with `-r` it sets it up as read-only.

The `mount` manual warns about it in the `-r` option: depending on the filesystem and its state, the system may still write, and it names ext3 and ext4.

## When it can't complete

What does ext4 do if there are pending changes and the device is read-only? In Linux 6.12, Debian 13's, **it refuses to mount.** It can't complete, and without completing, the data may not fit together.

To mount anyway there is the `noload` option: “don't read the journal”. It always goes together with `ro`, because with pending changes ext4 doesn't accept `noload` if it is mounted for writing.

`noload` has a cost. You see the disk **without** the last change: a file may be missing or something may look incomplete. It isn't an error in the copy. It is what was in its place when the power was cut, and you note it.

## A worked case

**Fictional case.** A mutual society has the image of a machine that was shut down in order, with **nothing** pending. Bruno mounts it with `ro`, on a device that allows writing. The hash doesn't change, and Bruno notes: “with `ro` nothing is written”.

A week later, Bruno does the same with the image of another machine, one whose power was cut. The hash changes. What failed? The conclusion. The first time there was nothing to complete: `ro` wasn't what protected the image.

With the device set to read-only, there would have been no need to know whether anything was pending.

## To complete

| How an image with pending changes is mounted | Does it write? | Why |
| --- | --- | --- |
| With `ro`, and the device allows writing | Yes | ext4 completes what is pending |
| With `ro`, and the device is read-only | No | … |

Complete the last reason on your sheet, and add what you are going to see on the screen. The answer is at the end of the practice solution.

> **Source:** all **link only**, in our own words. That ext4 completes the journal with `ro` too, that `ro,noload` prevents it and what risk it has, from the Linux kernel's [ext4 guide](https://docs.kernel.org/admin-guide/ext4.html); the `-r` warning, from [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html); `-r` on the device, from [losetup(8)](https://manpages.debian.org/trixie/mount/losetup.8.en.html); that it refuses to mount if it can't complete, and that `noload` requires `ro`, from the [ext4 code](https://github.com/torvalds/linux/blob/v6.12/fs/ext4/super.c) in Linux 6.12, Debian 13's version. The two locks and the mutual society are our own.
