# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.nco.package import Nco as BuiltinNco

from spack.package import *


class Nco(BuiltinNco):
    """NCO with a release newer than the pinned upstream package."""

    maintainers("xylar", "andrewdnolan")

    version("5.4.2", sha256="082a483ec08a8afe91a645cc2fcabae01c2070ae0cec9218c4ad43760dae4e5c")
