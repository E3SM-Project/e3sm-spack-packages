# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.moab.package import Moab as BuiltinMoab

from spack.package import *


class Moab(BuiltinMoab):
    """MOAB 5.7.0, and Eigen constrained to 3.x before it: MOAB enables the
    C++14 that Eigen 5 requires only from 5.7.0."""

    maintainers("xylar", "andrewdnolan")

    version("5.7.0", sha256="0203b8d83fe484d2f9b9c8e23db2228a305a87001c79ca9330164565e05fba64")

    depends_on("eigen@:3", when="@:5.6 +eigen")
    depends_on("eigen@:3", when="@:5.6 +tempest")
    depends_on("eigen@3.4:", when="@5.7: +eigen")
    depends_on("eigen@3.4:", when="@5.7: +tempest")
