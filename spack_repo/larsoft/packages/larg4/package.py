# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack.util.prefix import Prefix
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larg4(CMakePackage, FnalGithubPackage):
    """Larg4"""

    repo = "LArSoft/larg4"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.18.00"]

    version("11.01.00", sha256="248048b5a6c1342209fa0b8929fcaa748e4f46d1d6b047f65865fcd2778626df")
    version("11.00.00", sha256="2c0871ab2fa27af08ea08f17cc9e5746e96992e48f0b0dbe9404a09ecf855eab")
    version("10.21.00", sha256="cd2335a86cbf1fbc4c94b0f5e33d8808bcf0a92f96d7f1813ee4796e93356142")
    version("10.20.10", sha256="925f7c2f873afece2188d4c479f5043a1eddc4f89b2205f9d37dd20ec17ebb2c")
    version("10.20.09", sha256="420d4d7f768202da7301dd0f4073e8b3639fdeb5c8c76b758dc1b5d240a821eb")
    version("10.20.08", sha256="b88121f05dbadd62691bdb462d85cdea64d15dab92c1c1106943ab31d02d0e0e")
    version("10.20.07", sha256="8e426ac370b2f467e4d96197e6ae33f1753a52d2fa3049021d3eaa4cf90c5e0e")
    version("10.20.06", sha256="f63fb79361ba68f8f511ac852a6865fb5edf189f6b073b503ff7806ea5cdc52e")
    version("10.20.05", sha256="ccd070a9a0c36e6fd0607db0315b4d8d9f389f0f63b188d1cc88bf747248c4da")
    version("10.20.04", sha256="6fc8958be16d27c4a168fe930cc44d39ab77a0febbddb5ab25fa003fcc14a54c")
    version("10.20.03", sha256="5d4bfc1d6950eac56460fb51b46e8d32837dbc860e738f4e6651cc5529876dd6")
    version("10.20.02.02", sha256="882bb7d097939c6ebf14f5d5baa7b6acc5a1dd9480bd90a9cca65a521a072d17")
    version("10.20.02.01", sha256="3bd178e557ab0352cabcb2b8ddd78d09d7d69634cdd2bcb71c37dff096593bb3")
    version("10.20.02", sha256="7676ea6dc91596eab29e5de56a66c506fdac79b4f9828e7bcae63d582fc9a499")
    version("10.20.01", sha256="4bf1ad16dbb23d1846e6e93bf305b8f29ef55cf43573f870c7070292b0cc7af3")
    version("10.20.00", sha256="e0a3298d9ef9083c0b9c6963da0901d843540d6826a5d18ddd85f06d326f93f1")
    version("10.01.03", sha256="5a6aa1a26664905d6c467fc9b37cd62d1013ac6d5e66cc395a8aeecb63aea7d2")
    version("10.01.01", sha256="7342df284cc1077ad6b0558f1d9ea9af5a57086931df3daa5be4c3b8349808b5")
    version("10.01.00", sha256="0489eae228ceaf4e83e03ff79af2f47d2b173ea85d1d1cacb2e0532dcc693475")
    version("10.00.15", sha256="7d7869f7f1fefa5d7d19abacd5e2e17d58cbbc38ca026c5a7cbf8e0a3af1d329")
    version("10.00.13", sha256="a51f8f6a9333c8f2f260a61647e599c84e62e63fa378b23925f215bd87633605")
    version("10.00.12", sha256="561a02ea708fd4f1255717863f587c009b68dfe6f51f301a3f385ce1edb5ed3d")
    version("10.00.09", sha256="ffd8911bad84c0b48f441ef57091dd0a4b96abe1976dcb0ae4a8690b1206a086")
    version("10.00.08", sha256="f2c8de43173a9fbeb5812cf0e6475ede2e6deb70a8df1bc2e6db7ef9ca3f4d54")
    version("10.00.07", sha256="fa2f0ea4fec73cd0a0b34d5ef6e0d4f437831244c4c616cc45885c6125beae61")
    version("10.00.04", sha256="126814c20b77359c28aedd3b6150c9fb8677bb16a7a8c1ee77e14a8ae36d3802")
    version("10.00.03", sha256="1ffeb259e2986e185c9bef4c8ce08268c68d46938784e43745cbbe3a8a86c60e")
    version("10.00.01", sha256="89f414f6199ec8c0ca18ccb4c15ae0e4d89e5ffe4436ab3d1fe85a2610486955")
    version("09.19.03", sha256="0359f862e4a9a95f5dd1f70e37d6d577c2dc13458adf0060d13b01da30b1d751")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("art")
    depends_on("art-root-io")
    depends_on("artg4tk")
    depends_on("canvas")
    depends_on("canvas-root-io", when="@:09.19.03")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("clhep")
    depends_on("fhicl-cpp")
    depends_on("geant4")
    depends_on("larcorealg")
    depends_on("larcore")
    depends_on("lardata")
    depends_on("lardataalg")
    depends_on("lardataobj")
    depends_on("messagefacility")
    depends_on("nug4")
    depends_on("nurandom")
    depends_on("nusimdata")
    depends_on("range-v3")
    depends_on("root")

    @cmake_preset
    def cmake_args(self):
        return [self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd")]

    def flag_handler(self, name, flags):
        if name == "cxxflags" and self.spec.compiler.name == "gcc":
            flags.append("-Wno-error=deprecated-declarations")
            flags.append("-Wno-error=class-memaccess")
        return (flags, None, None)

    @sanitize_paths
    def setup_build_environment(self, env):
        prefix = Prefix(self.build_directory)
        env.prepend_path("PATH", prefix.bin)  # Binaries
        env.prepend_path("CET_PLUGIN_PATH", prefix.lib)

    @sanitize_paths
    def setup_run_environment(self, env):
        env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        env.prepend_path("FHICL_FILE_PATH", self.prefix.fcl)
        env.prepend_path("FW_SEARCH_PATH", self.prefix.G4)
        env.prepend_path("FW_SEARCH_PATH", self.prefix.gdml)
