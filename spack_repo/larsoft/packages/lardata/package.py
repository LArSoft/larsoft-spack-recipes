# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack.util.prefix import Prefix
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Lardata(CMakePackage, FnalGithubPackage):
    """Lardata"""

    repo = "LArSoft/lardata"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.16.00"]

    version("11.00.01", sha256="d268bb46d0639ac1e5fd8fcd37d24483ee738f3029449f17ed95e9f0b278959c")
    version("11.00.00", sha256="88c9e61d89f79379fc93431a02038e0a356471fc0944ecb7faf5e29d6c066d8a")
    version("10.02.01", sha256="67bd08ae5c264a2c97147ad79db1b19051146fec8f91a4e1ddf5618210cefa36")
    version("10.02.00", sha256="6543b13cc3dec57cf8d82e0da76d5320882a951b882c6b99048243864c309ab0")
    version("10.01.00", sha256="cb959f8c0bc69bce033f8eb7fe405f436d4e05b4bc0de94a89e94dd222c69e17")
    version("10.00.20", sha256="170be272bfcedaf63395d548b71ba3e9b25d81228577a3463c6a5c965d7ee39e")
    version("10.00.19", sha256="e36fb7f079b730acbc83c29cce70e585a78c013576562e624781c69d7c2e2ff5")
    version("10.00.18", sha256="d69a00b1d4c003685d0ffc5390bced18ae404d9eb7f9e77c4bda281a9babee87")
    version("10.00.17.01", sha256="1fb7891630c8b70c33cc21392e14e5807a0e6927a6e21a568b711f31421c0e8f") 
    version("10.00.17", sha256="dcab14b7d0ba098b89c60d041ad85663c6be2c2ba409c40a5c17f80fee3680d1") 
    version("10.00.16", sha256="092a1e0ecb7dff313c1ca32f85fdeba090396ba4004bdb112b6824886c69f82e")
    version("10.00.13", sha256="8d8cccba8d188c4a4caba8c9b70d1af9bd10b518b0900ab8e2dbba3f4a596b8a")
    version("10.00.12", sha256="d3333d9a95be4cda5ea95f6b365ea58d34c12fa35410716bf5d4c96bf4402c82")
    version("10.00.11", sha256="591f041c29621c2223b24ca7056a681dc5db41de2c81736db77125b5034471fc")
    version("10.00.10", sha256="6364673547b5d799003ca97f5b92f4d9b2ba618c0a71371ed8a7b08d1b86fa44")
    version("10.00.08", sha256="e6265a34e46207f584313d7002a1172d1ab35f36da3456a4da8a1402d9cb2969")
    version("10.00.07", sha256="e7f215b9999ec612f9bc3b4d26102ec57bc4045decdf3e87b3f20d1ce44ab62d")
    version("10.00.04", sha256="f0423ae74755a9f38515537d3c89987ab6d07c083c3622a85d2857477eb03220")
    version("10.00.03", sha256="8699796ce946e65cef398e53de7f88ed36d5c16d38b9691129a386fdcc6b07f6")
    version("10.00.01", sha256="bec99f0d4d58f268f0300f8f57538261259308e14f9d5e6faa6e13f82bf83749")
    version("09.17.00", sha256="040d2dc31a0fd842c79d52442e8ab779f0b92873e5e2ebcd5ef50e6a716d97aa")
    version("09.16.03", sha256="2a0eff1beaab479f0603df7be676ab47edd61f24787da0eef66febc168986595")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")
    depends_on("canvas-root-io", type="build")  # For dictionary-building in tests

    depends_on("art")
    depends_on("art-root-io")
    depends_on("boost +date_time+serialization+test")
    depends_on("canvas")
    depends_on("fhicl-cpp")
    depends_on("fftw")
    depends_on("larcore")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("lardataalg")
    depends_on("lardataobj")
    depends_on("larvecutils")
    depends_on("messagefacility")
    depends_on("nutools")
    depends_on("postgresql")
    depends_on("range-v3")
    depends_on("root+fftw")

    depends_on("nusimdata", when="@:09.16.03")

    @cmake_preset
    def cmake_args(self):
        return [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("IGNORE_ABSOLUTE_TRANSITIVE_DEPENDENCIES", True),
        ]

    def flag_handler(self, name, flags):
        if name == "cxxflags" and self.spec.compiler.name == "gcc":
            flags.append("-Wno-error=deprecated-declarations")
            flags.append("-Wno-error=class-memaccess")
        return (flags, None, None)

    @sanitize_paths
    def setup_build_environment(self, env):
        prefix = Prefix(self.build_directory)
        env.prepend_path("PATH", prefix.bin)  # Binaries.
        env.prepend_path("CET_PLUGIN_PATH", prefix.lib)
        env.prepend_path("FHICL_FILE_PATH", prefix.job)

    @sanitize_paths
    def setup_run_environment(self, env):
        env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        env.prepend_path("FHICL_FILE_PATH", self.prefix.job)
