# ossys-iconsets

The icon set Elementary: a component of OSSys. It
holds the icon set Elementary (/usr/iconsets/Elementary), pictures from the
elementary-add icon theme, with eleven drawn for OSSys in its manner
(Elementary/own), and make.py, which made the set.

Licence: GPL-3.0-only (the pictures; make.py is OSSys's own, BSD-3-Clause). NOTICE
says which files are under which licence; the recipes and tests are OSSys's
own, BSD-3-Clause.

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

## Where it lives

Its repository is named in the base's `components.json`
(https://github.com/ossyscloud/ossys-iconsets), which pins the commit the base is
built with. In a checkout of the base it sits at `components/ossys-iconsets`, or
`pnpm components fetch` puts it in `.cache/components/ossys-iconsets`.
