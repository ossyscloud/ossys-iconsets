# ossys-iconsets

The icon set Elementary: a component of OSSys. It
holds the icon set Elementary (/usr/iconsets/Elementary), pictures from the
elementary-add icon theme, with twelve drawn for OSSys in its manner
(Elementary/own), and make.py, which made the set. Origin: the owner's copy of
the theme, the archive `elementary-add.zip` of 1 May 2023, by Alexey
Varfolomeev, drawn from elementary's icons (https://github.com/elementary/icons;
Ubuntu's source package `elementary-icon-theme` is a copy of those), Numix
Circle and elementary-plus; the theme states no version (`Elementary/doc/SOURCE`
says what a comparison with the archive found).

Licence: GPL-3.0-only, the pictures and OSSys's own files alike (make.py, the
twelve pictures drawn for OSSys, the tests); the package's copyright file gives
elementary's icons as GPL-3.0-or-later, which allows conveying them under
version 3 only. NOTICE says which files are whose.

Optional: an image built without it simply does not offer the set. It
builds on the base.

## How it is built

`pnpm image` packs each icon set (`iconsets`) as /usr/iconsets/<name>, with
its doc/ as /usr/share/doc/iconset-<name>.

## Tests

Its own tests are in `tests/`: Vitest files (`*.test.ts`, the whole stack in
Node) and Playwright specs (`*.spec.ts`, the desktop in a browser). They import
the base's helpers only from `@ossys/test-kit` (the base's packages/test-kit),
so they are run from a base checkout, against the image as built there:

    pnpm components check ossys-iconsets            # its Vitest files, and its specs in Chromium
    pnpm components check ossys-iconsets --record   # the same; once they pass, `tested-with` in component.json

The base's `pnpm check` runs them when this component's files have changed,
and `pnpm check:full` always, in both browsers. The base's own tests do not
assume this component. The recipes' own tests (`ports/<name>/test/run.ts`) are
run by hand with node, as each says. `component.json`'s `tests` lists them all.

Here: `tests/iconsets.spec.ts` (Elementary's drawings of the bundled applications' icons).

## Corresponding source

The set's pictures are SVG files, the form in which they are drawn and changed: this
repository, at the commit the base's `components.json` pins, is their complete source
(`Elementary/doc/SOURCE` says which theme they come from and what `make.py` changed).
Whoever serves an image with the set conveys it under GPL-3.0, and offers its source by
offering this repository at that commit from the same place, or from another server they
make sure stays available (GPL-3.0 section 6(d)).

## Where it lives

Its repository is named in the base's `components.json`
(https://github.com/ossyscloud/ossys-iconsets), which pins the commit the base is
built with. In a checkout of the base it sits at `components/ossys-iconsets`, or
`pnpm components fetch` puts it in `.cache/components/ossys-iconsets`.
