# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack.util.prefix import Prefix
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larevt(CMakePackage, FnalGithubPackage):
    """Larevt"""

    repo = "LArSoft/larevt"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.10.00"]

    version("11.00.01", sha256="ef5f20031ee4122d677187d994525eb7c08e78734e85db4fb66718e2f521e174")
    version("11.00.00", sha256="79a7f42a9ba1cb67c951a58e083652d4478396f910a9f886930515b4a67fe13a")
    version("10.00.26", sha256="75d3752786b6fb5b4fee5440359b6919762c84e71f044a54db4f30e6a62f612e")
    version("10.00.25", sha256="4fcbb21fc9e161ef6cff2b49c4db2639c47b0c8b69bced1d3b3cdbb93e8e727a")
    version("10.00.24", sha256="3c5e54637af832f8d090519a9e27b967bf2b2383229165960a4ce2667d960659")
    version("10.00.23", sha256="5b3f88c70c5638d779ae0827212132f6a3e09243b6e18fcffbf022fd84375e0a")
    version("10.00.22", sha256="70e36ad004567c1d060e948c5e71da230ce96b05521dc2f766a79f6b385a0042")
    version("10.00.21", sha256="84def24ba74cee10bc4e5233dd8b24e81a12de2c805b266bdfcb7d655379755e")
    version("10.00.20", sha256="1d04918154a6522e71deb32a5c3737bc44b65b5c26069c057d3600b80e83c560")
    version("10.00.19.02", sha256="c9a4e88e5bd6e0fbbf36ffbba2ed77cbe5a2fb722847ab774749d509ba411c56")
    version("10.00.19.01", sha256="ddbf380f5e3f431edf27b44c078727e189bf8fd99d012b7ac960650bcb1e4ade")
    version("10.00.19", sha256="2207702cd2ed78145627780ac2dc00b83086c28980abc28c2dd3f8ee7b726c52")
    version("10.00.18", sha256="c3d224cb92344b0e555154f603ce116ad1e569d1ffa1de65d5c5323845da01f1")
    version("10.00.16", sha256="cc2633bdc3013a602e53b2d5be48ec57dd7930700b09a386d940e45517bba81e")
    version("10.00.15", sha256="1b86bf2f8c3ea5e721d459e88e29ace19908f92023ad879fc447b1cac1e5ab2a")
    version("10.00.14", sha256="f9a2606033c44f79b285da373e25f570e5f0e7999cd94a5ce7b5a0547482186c")
    version("10.00.12", sha256="7acadfbd0ad79d1b28aceab5ea3e4f408442044aa43e2e142409b6e1c63a9321")
    version("10.00.11", sha256="7c15a795ad1f50f4d19057929f8bed2fbc36c8e621f5816d911c521d6353a9c8")
    version("10.00.08", sha256="026eeabce2b01c15fcd90effa6e05a2ebe125709b2b09d7ef5c1732eb09a5241")
    version("10.00.07", sha256="bafaf49674522515109e89321f13f1157e27b32999e487f4e48aac1b3bb0ff18")
    version("10.00.04", sha256="750db876087641ca736d7465e86fa6dac43a1493ef3a6e9c8e030c4d8eb615bd")
    version("10.00.03", sha256="8456cca33b8437d234ed3c4c7c8d7ea677da77805a683bfc3111a0e6a2243992")
    version("10.00.01", sha256="eb90abf975f61a4fd89ec98d42ffb02f3b4c79f2940e317dcb79498b4184cf0e")
    version("09.10.07", sha256="f8827eee1aec519a7b13c11460b505278df00fcd911abd008001fdf64dcf5762")
    version("09.10.03", sha256="3165ae94c7dab00d5e783be9c63a485ebbca435d9d43f0e19d6b822e98a17c3c")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("art")
    depends_on("art-root-io")
    depends_on("canvas-root-io", when="@:09.10.03")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("fhicl-cpp")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("larcore")
    depends_on("lardataobj")
    depends_on("lardata")
    depends_on("libwda")
    depends_on("messagefacility")
    depends_on("nusimdata")
    depends_on("root")
    depends_on("sqlite")

    @cmake_preset
    def cmake_args(self):
        return [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("IGNORE_ABSOLUTE_TRANSITIVE_DEPENDENCIES", True),
        ]

    @sanitize_paths
    def setup_build_environment(self, env):
        prefix = Prefix(self.build_directory)
        env.prepend_path("PATH", prefix.bin)  # Binaries
        env.prepend_path("CET_PLUGIN_PATH", prefix.lib)

    @sanitize_paths
    def setup_run_environment(self, env):
        env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        env.prepend_path("FHICL_FILE_PATH", self.prefix.job)
