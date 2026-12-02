# e3sm-spack-packages

A [Spack](https://spack.io) package repository (namespace `e3sm`) with the
packages that E3SM tools need beyond what the `builtin` repository from
[spack/spack-packages](https://github.com/spack/spack-packages) provides.
[mache](https://github.com/E3SM-Project/mache) registers it ahead of `builtin`
when it builds Spack environments, so a package here shadows the upstream
package of the same name.

## Using it

Register the repository ahead of `builtin` in a Spack 1.x instance:

```bash
git clone https://github.com/E3SM-Project/e3sm-spack-packages.git
spack repo add --scope site e3sm-spack-packages/repos/spack_repo/e3sm
spack repo list   # e3sm must be listed before builtin
```

## Packages

Packages that exist upstream subclass the upstream recipe and carry only the
E3SM delta. Each is deleted here once the pinned `builtin` release provides it.

| Package | Why it is here | Upstream |
|---------|----------------|----------|
| `albany` | E3SM-only: Albany land-ice model with compass tags and variants | not upstream |
| `trilinos-for-albany` | E3SM-only: Trilinos configured for Albany | not upstream |
| `e3sm-scorpio` | versions 1.8.2–2.0.4; lowercase Fortran modules with `cce` | [spack-packages#6571](https://github.com/spack/spack-packages/pull/6571) |
| `esmf` | drops the run-time `python`/`py-pyyaml` dependencies (ESMX), which would put a Spack python in the view; NetCDF `split` mode on Perlmutter, Chicoma and Frontier; `libstdc++` link path with oneAPI | E3SM-specific |
| `metis` | `pic` variant, so the static library can be linked into Trilinos's shared libraries in Polaris's Albany environments | not yet submitted |
| `moab` | version 5.7.0; CMake builds from 5.6.0, with Bitbucket tag archives as the source; constrains `eigen` to 3.x through 5.6.0, which does not build against Eigen 5 (C++14). A copy of the #8073 recipe, not a subclass (see the comment in `package.py`) | [spack-packages#6566](https://github.com/spack/spack-packages/pull/6566) (`eigen@:3`), merged 2026-09-21; [spack-packages#8073](https://github.com/spack/spack-packages/pull/8073) (5.7.0, CMake) |
| `nco` | versions 5.4.0, 5.4.1, 5.4.2 | [spack-packages#6551](https://github.com/spack/spack-packages/pull/6551) (5.4.0), merged 2026-09-21; [spack-packages#6838](https://github.com/spack/spack-packages/pull/6838) (5.4.1), merged 2026-10-05; [spack-packages#7388](https://github.com/spack/spack-packages/pull/7388) (5.4.2) |
| `netcdf-c` | version 4.10.1; `MPI_Comm_f2c`/`MPI_Info_f2c` detection with MPICH-based MPIs | [spack-packages#6569](https://github.com/spack/spack-packages/pull/6569) |
| `netcdf-fortran` | versions 4.6.3, 4.6.4 | [spack-packages#6568](https://github.com/spack/spack-packages/pull/6568) (adds 4.6.3 and 4.6.4), merged 2026-09-21; drop with the first `builtin` release after v2026.06.0 |
| `parallel-netcdf` | version 1.15.0; no `-fvisibility=hidden` for Fortran, which breaks the `ifx` build | [spack-packages#6570](https://github.com/spack/spack-packages/pull/6570) |
| `parmetis` | `pic` variant, as for `metis` | not yet submitted |
| `tempestextremes` | versions 2.4, 2.4.1, 2.4.2 | [spack-packages#6567](https://github.com/spack/spack-packages/pull/6567), merged 2026-09-21; drop with the first `builtin` release after v2026.06.0 |
| `tempestremap` | grid-element tolerance patch for high-resolution meshes in mbtempest; missing `c` build dependency | patch E3SM-specific; `c` dependency already on `develop` |

Not carried over from the retired `E3SM-Project/spack` fork: `nco` 5.3.9,
`netcdf-fortran` 4.6.2, `hdf5`, `visit` and the `trilinos` cmake bump are
upstream at the versions E3SM uses; the `boost` and `rhash` patches were for
Intel classic compilers, which mache no longer supports; `superlu` shared
libraries were only needed for Albany `+optimization`, which E3SM does not
build.

## Tested against

The `concretize` job in CI concretizes every package and every spec in
[`ci/specs.txt`](ci/specs.txt), which mirrors what E3SM-Unified, compass and
polaris request, for each pair in [`ci/versions.yaml`](ci/versions.yaml):

| Spack | spack-packages (`builtin`) |
|-------|----------------------------|
| v1.2.2 | v2026.06.0 |

The `install` job builds the cheaper packages weekly and on request.

## Tags

Tags are `vYYYY.MM.N`, where `YYYY.MM` is the oldest `builtin` release in
`ci/versions.yaml` at the time of tagging and `N` counts tags for that era
from zero. Tags are independent of mache releases; each mache release records
the tag it uses in its own `pins.yaml`.

## Contributing

- Directory names use the v2 convention (`trilinos_for_albany`).
- Import build systems from `spack_repo.builtin.build_systems` and upstream
  packages from `spack_repo.builtin.packages.<name>.package`; import nothing
  else from `spack.*` other than `spack.package`.
- Extend an upstream package by subclassing it, not by copying it. A change
  inside a builder is made with a builder subclass named after the build
  system in the same module.
  The exception is a change a subclass cannot make, such as taking away a
  variant or dependency or switching build systems: then copy the upstream
  pull request's recipe whole, with its patches, and say so in `package.py`.
- Every package lists `maintainers("xylar", "andrewdnolan")` plus the
  package's upstream owner.
- A version or fix that is not E3SM-specific is submitted upstream when it is
  added here.
- Style follows spack-packages: `ruff format` and `ruff check` with the
  configuration in `pyproject.toml` (`pip install -r ci/requirements.txt`).

## License

This repository is licensed under the BSD 3-Clause License (see
[LICENSE](LICENSE)). Files derived from spack-packages, including subclass
modules that reuse upstream code, keep their upstream header and are
`SPDX-License-Identifier: (Apache-2.0 OR MIT)`; E3SM-authored files carry a
BSD 3-Clause header.
