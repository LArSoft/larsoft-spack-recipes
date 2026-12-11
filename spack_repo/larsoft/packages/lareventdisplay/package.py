# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Lareventdisplay(CMakePackage, FnalGithubPackage):
    """Lareventdisplay"""

    repo = "LArSoft/lareventdisplay"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.10.19"]

    version("11.00.02", sha256="dd048ebee2c42c923fb64413552ee0fc145fe47970358f56f937d9036c813782")
    version("11.00.01", sha256="59478c6c7a26c5105a41d338789aad8e82b3df49128aa37f6f92774d56fddbc8")
    version("11.00.00", sha256="fe894666159710293214e941bdc292695712654fb8fc1c23ee4d8820d09c3986")
    version("10.01.17", sha256="b6e4830154020b3927b51e4b824e490f88363dd1c092a448616acba3262bfcdd")
    version("10.01.16", sha256="36276e1afa7a48b0d3915776aa1d9ae0f80ab35b6280c6f8e8d6f4dd972f3f0f")
    version("10.01.15", sha256="395bc99ad989a288c3437392f9c238360b780dc5bb4233e500d58921e90d233a")
    version("10.01.14", sha256="be538d537755f65d91e2a6dfc00c6a75d8f60e89b25f384f2ca86a8428c4af81")
    version("10.01.13", sha256="e9bf01c3051925d8c29e68e0deabea5e826b2ceb2c1e8832787272cafed4bca3")
    version("10.01.12", sha256="64d9bca48227c4946c8c818ea1f20726d0b93c06f5bc840a3e98852313ee3d65")
    version("10.01.11", sha256="178148f86b1585d5c0cc6a93fb73a4c09e0ead1d34ae445275440170fdcff13a")
    version("10.01.10", sha256="822cd875a2039fef5c1f6cb3135ef47d458d73d23f6d42f8157d2f7bde022e00")
    version("10.01.09", sha256="d489c066ea62dc6e60f64c881c65d5199563938a7c7e02db51f702ede39ac008")
    version("10.01.08", sha256="a21187c8725e6ea638d46c34097cbc559580ccc256ee79f8b9c3bd60582424cc")
    version("10.01.07", sha256="bfdfc296363d4d41583c30f9ac4f5e6755edc05d1cc5aeffbfa373595a83d5cc")
    version("10.01.06", sha256="bc7947804555956dca9a7914dcaabf379121be8b6056ba93e679ac1ca4cf95df")
    version("10.01.05", sha256="6c94ed2a7a64827a2c4f12fae6f0c36b0638d5c429e2c2197aab338e4a3eef36")
    version("10.01.04.02", sha256="cbd0bf8005ee5b3de02cb13c543137f331738c326c4525774e1c39eeae4f9134")
    version("10.01.04.01", sha256="c9cb7e5ac18739244790edd8b41d5bc0af307f5af323529e14fff24b90318983")
    version("10.01.04", sha256="39a76b81872756f4c229c3049d9dc9a88e9e50288ba0918ed0a6b264ff4afaa8")
    version("10.01.03", sha256="078c372feb913b1a941d2739aa25a85d955ec5894a2b8cbf500177b2b5a3781e")
    version("10.01.02", sha256="111b60f7c67fdae07d16448f4376cf8ba7d5a8cdd2ff3121a1e9fbbf27d24678")
    version("10.00.33.02", sha256="3d6a9164599f636732a564d4c4d9d2961630bc85eb989571055be5cdb83300dc")
    version("10.00.29", sha256="3caf3ba9578bdeb5e6e9ae3a4a88d0208f60c826ab92b7787b440d27118cb99f")
    version("10.00.28", sha256="3edfb274a58679d62c5db277c1ffb8498d6d0b1e241d5faea5f0304247751e06")
    version("10.00.27", sha256="b57a9f7b8a46c1b36aa125364016eec6442574a6fafa95c17e10c7cad254215a")
    version("10.00.26", sha256="579187726e1549f1277b7ee8647f9fa431a86f71008b5296c1bc028337863971")
    version("10.00.23", sha256="707e87c7da7094d9da27c333a40460391288f6146acb7e269168821001d0345c")
    version("10.00.20", sha256="7b0880ed1ab19cf68f1554bd18e91ca9a414afa61a3fef59ddf447a3c57a114f")
    version("10.00.19", sha256="7c216b7e91632f28156cbd1c96aac883542e6ae68c2b26adbef5bd40987426f6")
    version("10.00.15", sha256="e58f098e4f82daa0116a20be1f5d40d5b90ec38ff0c921664d7d5ab99d6aa1fe")
    version("10.00.14", sha256="56509d9f5fa720189d5c7619a2a4deb016d883804b0254850a441cb87210fed4")
    version("10.00.13", sha256="9058d99f79b11ff161edd28db8db62592fe75d004854547c9225da25f30c24cb")
    version("10.00.07", sha256="c8059f5c26c7858a78616ecaa8fa4460a921a70d5690f0d46b12f8edfb654054")
    version("10.00.06", sha256="8ab21409bd86e86a1d60856f59c384b46659d9fae92ccdbb7bd9e096819dd151")
    version("10.00.02", sha256="798b53cccc653f946082da1cb2cef5f645e2ada7318c1a21bd60c05f15b2e756")
    version("09.11.14", sha256="8b4f8dc4006014801795c9455718031c6de302150b49dbf08ec55fe6c801668a")
    version("09.11.05", sha256="ed021c8b5632e435026b5ebe4eb33dfceaed8764e2fa90d9735d764e93938253")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("art")
    depends_on("canvas")
    depends_on("canvas-root-io")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("eigen")
    depends_on("fhicl-cpp")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("larcore")
    depends_on("lardataalg")
    depends_on("lardataobj")
    depends_on("lardata")
    depends_on("larevt")
    depends_on("larsim")
    depends_on("messagefacility")
    depends_on("nuevdb")
    depends_on("nusimdata")
    depends_on("root+x+opengl")

    with when("@:09.11.05.01"):
        depends_on("art-root-io")
        depends_on("zlib-api")

    @cmake_preset
    def cmake_args(self):
        return [self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd")]

    @sanitize_paths
    def setup_run_environment(self, env):
        env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        env.prepend_path("FHICL_FILE_PATH", self.prefix.job)

    def flag_handler(self, name, flags):
        if name == "cxxflags" and self.spec.compiler.name == "gcc":
            flags.append("-Wno-error=deprecated-declarations")
            flags.append("-Wno-error=class-memaccess")
        return (flags, None, None)
