# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack.util.prefix import Prefix
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larana(CMakePackage, FnalGithubPackage):
    """Larana"""

    repo = "LArSoft/larana"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.14.19"]

    version("11.00.02", sha256="c5a1ca08f64e6bfa3921a6a020b88976f1d09a8487b4578b24b76362ef2e7e73")
    version("11.00.01", sha256="b459cd7caf7d50c65eafbea5f43441d0d1eafe451f68639af6020348be72e849")
    version("11.00.00", sha256="dbcd2bb63c9b8d69e2b3399789bbbdaab34a91ba5e19282bd68c07f878d68b4b")
    version("10.05.01", sha256="9873594e2dbbf61aa43df0a7c336b9670eb105dc5991fe0d971dc838824e9884")
    version("10.05.00", sha256="cea31af0d7b85c885f23c481544bbb61f4f529346c593bcb8083f8c1c5c05096")
    version("10.04.01", sha256="6098ea5bbd91a9a7b06e96ad5503ada4f0676489933473d4c84e63e16a434e4b")
    version("10.04.00", sha256="249b7eb7634737e80758192708ef47a8113d8dae9ff3b6d5fb9ad73b98cb52b2")
    version("10.03.03", sha256="32d879fb2a86fe1dcd5821cc110edf3355d00e817d9437b28afa0207433a62e0")
    version("10.03.02", sha256="ef44bc3b06e76a948c95c110a4f31ca059d7c60d48fa135eaf7f87e4616d6771")
    version("10.03.01", sha256="0389d0b94cddfbcfd83086c854d7b9eb80da8f35c856461389bff562974f0a5b")
    version("10.03.00", sha256="884405c518f0620193bac5128f62cb3dfd8d8fcdcbb63741d12eeafc8ac5c68d")
    version("10.02.09", sha256="f886c086e92fe5cfbda979241a7ed560b54d4b308fed6c5062ea2c62d0062dcf")
    version("10.02.08", sha256="c182f6611fa37401cc2f6bbe43c7c8f9ab40219b6b2c6f53c81acbf2ddb123d6")
    version("10.02.07", sha256="7a5753eabdb62b1647ea343dc971ecbe6eb9679d68f8d74126fec155b11a377d")
    version("10.02.06", sha256="392aec6c93d2eacc1afc0dff3b49316ff6399263f99f5d9b46dc2626ca56d6e1")
    version("10.02.05", sha256="4e9bf94e5f6241075964280c09017af5122d71d8717e0b928dc3f0983db5c218")
    version("10.02.04.02", sha256="05dc20613b4ac41778e94d8bc003f279598338fc7916d47fcfb8575b6ec8b78e")
    version("10.02.04.01", sha256="f7e13a0316ba58dba8073e58cacf5d5195d2e621377e33d671435ca23551b40d")
    version("10.02.04", sha256="091d8bf9c1f402fc2207e991a65dcefd2c809ae3f61687ef3e506a3be1e47c75")
    version("10.02.03", sha256="5a0fd473e94ffd82c1d766faca34b646496c20bb5b0e54e33d6b95b9a23f85b0")
    version("10.02.02", sha256="e19c6103bb87729b71bd44a02533368f163ff427b44e9bd950b68c374d09c0db")
    version("10.01.02", sha256="e2128b9ffd469ef9d62f6d6c3e8417b226fca8b89d7ea25838118ac52180ddb3")
    version("10.01.01", sha256="9d44a6f63ce3de5cd048c13216331bb40d1429e149c089ce935ce53520afe850")
    version("10.01.00", sha256="fbc8163d8f58e721906a1cb61d41016d93884b81f7513b491913d86678a0e301")
    version("10.00.24", sha256="a0f9bcfe874655832eafcf43b2676035c1e797d70bda70336da1d75dce7d4f8c")
    version("10.00.21", sha256="c62f4c88e92d10bafa9d52fe086df40e928ac00041ceaa8dd4896a452ea39665")
    version("10.00.20", sha256="f62d136360ccd82d3beb9ba43687384b884833b7a5baa75eabde278bdce4930d")
    version("10.00.16", sha256="0ac8413d3d2c9332886a80659a764b680d104260a2773056938bad2cd4278b57")
    version("10.00.15", sha256="e1ed411bd51b15552faf1e0cd882e08b0fd19f13286bd5f31c3cae76641ef21e")
    version("10.00.14", sha256="b9a0e437aeeb0ac56db2dfcc05c24fca8ea5b4693400199d307cc9d4bc09a6fc")
    version("10.00.07", sha256="bd08f4b0115ae68622d2e5037ee57e98479dca8314c69e14cd98ceaaf0f7e5b8")
    version("10.00.06", sha256="474fa3e1cdb83fa55a2f3a4fbfe3dab7a96e6a3961155202e6b62e4079b4a317")
    version("10.00.02", sha256="67ee61f9e2cfb1878199a1580f6f2fca119efc74babed8edf76ee9e58464b6e3")
    version("09.15.14", sha256="e476411f3e8ae9b7b81dc32af011a417c5e9de1d9fda1764d78ee941fcf4e384")
    version("09.15.05", sha256="23c61e4f00d1e9d14da1da3378541b67f9852174cac4bd8965b28cbca091dc60")
    version("09.14.19", sha256="ea7de5c605cb92b73746615329a13778c769e8b24e6a04d05df8655e40912a28")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("cetmodules", type="build")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("art")
    depends_on("art-root-io")
    depends_on("canvas")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("clhep")
    depends_on("fhicl-cpp")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("larcore")
    depends_on("lardataalg")
    depends_on("lardataobj")
    depends_on("lardata")
    depends_on("larreco")
    depends_on("larsim")
    depends_on("nug4")
    depends_on("nurandom")
    depends_on("nusimdata")
    depends_on("root +tmva")

    with when("@:09.15.05"):
        depends_on("canvas-root-io")
        depends_on("eigen")
        depends_on("larevt")
        depends_on("postgresql")

    @cmake_preset
    def cmake_args(self):
        return [self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd")]

    @sanitize_paths
    def setup_build_environment(self, env):
        prefix = Prefix(self.build_directory)
        env.prepend_path("PATH", prefix.bin)  # Binaries
        env.prepend_path("CET_PLUGIN_PATH", prefix.lib)

    @sanitize_paths
    def setup_run_environment(self, env):
        env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        env.append_path("FHICL_FILE_PATH", self.prefix.job)

    def flag_handler(self, name, flags):
        if name == "cxxflags" and self.spec.compiler.name == "gcc":
            flags.append("-Wno-error=deprecated-declarations")
            flags.append("-Wno-error=class-memaccess")
        return (flags, None, None)
