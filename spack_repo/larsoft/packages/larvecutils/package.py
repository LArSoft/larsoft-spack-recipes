# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larvecutils(CMakePackage, FnalGithubPackage):
    """Larvecutils"""

    repo = "LArSoft/larvecutils"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00"]

    version("11.00.00", sha256="f53e583cfc3c11bab3b00088e6f130323430ebf7d67e9788f45d095f9c26f449")
    version("09.04.04", sha256="727fc4a79c0eeffacf86b4261819efe00b750a6c718e54c3f7926be81c27263f")
    version("09.04.03.01", sha256="9ac920006b8933e3ac93d82c5660796afe59271943f1da88fd7e0d128ce5664b")
    version("09.04.03", sha256="f419f2342366001ee1893ac216515ba0fe66d30fcee0194d5da1ee92b6d274f1")
    version("09.04.02", sha256="823c9496bced1f6e298cc7dfab2ca1c8d718e37e551f333329667bbc9632fcc6")
    version("09.04.01", sha256="7fea92e69149956355d5c124365a9fa54a783d30bc454f63377845cb1a945cd9")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    def patch(self):
        filter_file("find_package\(OpenMP EXPORT\)",
                    "find_package(OpenMP)",
                    "larvecutils/MarqFitAlg/CMakeLists.txt")
        filter_file("PUBLIC OpenMP::",
                    "PRIVATE OpenMP::",
                    "larvecutils/MarqFitAlg/CMakeLists.txt")


    def cmake_args(self):
        return [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("IGNORE_ABSOLUTE_TRANSITIVE_DEPENDENCIES", True),
        ]
