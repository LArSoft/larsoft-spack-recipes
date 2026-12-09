# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack.util.prefix import Prefix
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Lardataalg(CMakePackage, FnalGithubPackage):
    """Lardataalg"""

    repo = "LArSoft/lardataalg"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.17.00"]

    version("11.00.01", sha256="2d79c464fa285abaef78b9217e59112302b9f4e94c87c69f6c7017e577dae067")
    version("11.00.00", sha256="31d0301b98e6d8e07bf5d68b85f55075c57860ba0e03d9b8f82563fd3ae078d4")
    version("10.03.01", sha256="94d8c97239e2001f8c85151612fcf36284f3b9584f5074b070a0facd25d6affa")
    version("10.03.00", sha256="f63df37988998b8e31a467e6f5baf3867bb7a617bf320348bfb13976dff617f0")
    version("10.02.04", sha256="51585c63abb0380bb47b4ccf5a891a8b54b4639e97194347db36ab8a90296362")
    version("10.02.03", sha256="01531b58dc5641c5b26098282b7937bdba94c460b6c02757d02f2701ca7aeebb")
    version("10.02.02.01", sha256="964d10a1056b02f31b4ae91e0e37836190479c9ca2fa01611ed1a84c3b4b166a")
    version("10.02.02", sha256="7b3b4ddacbea690ebfc011d802f6ba08700048ec1000f3dac609113320b54c83")
    version("10.00.03", sha256="fd978385f433556d9eddfbea6e49b5c7ec46cc2b49da54f620cf9297b8e2b432")
    version("10.02.01", sha256="711b560d83d51d543f26a0000763087dc91d9d5bc26dadbfd3735a24dddbdc8e")
    version("10.01.04", sha256="2dfe8e6e52ba91aec584a47092a00aab55b8784cf043e66b4729399d51e8bcaf")
    version("10.01.03", sha256="9ae2b8e463174414770327d84e3857e57ac62f3612b1b7a2f6861b8df9e85407")
    version("10.01.02", sha256="9f76c35ebe26f20a313d6f3bc094ccc912f97876acf8926839a2dbd1ca5a63a1")
    version("10.01.01", sha256="3c5bcad95831818053d4fcaa06acd24abc090dd22359dcf84f59f8ef1802fff5")
    version("10.00.06", sha256="56666dae274fd9a8ca7e8b9f83be69894894b48689931b425944445df7071eb9")
    version("10.00.05", sha256="be1df789494d86fd7591962b6607f4afe110ea9b5f8e18992b12f68c697f7ea4")
    version("10.00.02", sha256="9a319ad43ec3f908307c1908dc74a3609e786a0be1a8bcc58238001434071d77")
    version("10.00.00", sha256="4ffbad40ad4dd5c4db0b7249eabd602644f536585dc86880f52f155a94438395")
    version("09.17.07", sha256="34494af1bf6a7486cc1001fdce969decef8b070838eece1852cac85b57143aa1")
    version("09.17.03", sha256="51097ce209b23101a05ea4b50b7ec5e936ba1762985f5f996d5f4de6b9cbe911")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("boost+test")
    depends_on("canvas")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("fhicl-cpp")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("lardataobj")
    depends_on("messagefacility")
    depends_on("nusimdata")
    depends_on("root")

    @cmake_preset
    def cmake_args(self):
        return [self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd")]

    @sanitize_paths
    def setup_build_environment(self, env):
        prefix = Prefix(self.build_directory)
        env.prepend_path("PATH", prefix.bin)
        env.prepend_path("FHICL_FILE_PATH", prefix.job)

    @sanitize_paths
    def setup_run_environment(self, env):
        env.prepend_path("FHICL_FILE_PATH", self.prefix.job)
