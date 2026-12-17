# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.tempestremap.package import Tempestremap as BuiltinTempestremap

from spack.package import *


class Tempestremap(BuiltinTempestremap):
    """TempestRemap with the grid-element tolerance relaxed for the
    high-resolution meshes used with mbtempest."""

    maintainers("xylar", "andrewdnolan")

    # Relax tolerance for valid grid elements, needed by high resolution meshes
    # in mbtempest
    patch("grid_elements_tolerance.patch", when="@2.2.0")
