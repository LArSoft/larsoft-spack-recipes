# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack.util.prefix import Prefix
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larsim(CMakePackage, FnalGithubPackage):
    """Larsim"""

    repo = "LArSoft/larsim"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.40.01"]

    version("11.01.01", sha256="7bdeff120a96496979d1eef03410ac28e8d8c82ae5857c500e76487550927792")
    version("11.01.00", sha256="cb897297ca081bbcc87062160c846cd24bbb3bbd1844b913ecac1e3dc36a47e6")
    version("11.00.00", sha256="3b8161fa9e005ea6fa9209dc721bd76ad4406a54b966fd628e8e84a4ebe3aaac")
    version("10.24.02", sha256="49b1e9fd27a1092d87dce1c591354a31ec927fa92050f4005ca8be767d88de1c")
    version("10.24.01", sha256="07074e6572f89374037173f5439f6020e2ea35bab2b656642d4e5d3ad125a8ab")
    version("10.24.00", sha256="d5c8d292f4240fc90685473437eb91b0a0fc431760270f5e3f130e79020fa655")
    version("10.23.02", sha256="b5be78fab969605bf2c4de7909e2077abb242259525189a960bb3dd65714e1c9")
    version("10.23.01", sha256="98ab9b713d48e9284d6b8e3848db1078d2f27899fb7c6150b47e09cd92553c11")
    version("10.23.00", sha256="6c12e0e4045b7ba8dd91d803c2e4ed1e5a8042f9144867af9404e5d6a1619973")
    version("10.22.01", sha256="b85e6918485b5b3d3d9c231b39d3070e6b615168204d34394be155834e115dcf")
    version("10.22.00", sha256="e0dbb9db6eeff732809624b3705d152b4f5705a3945cd5d0a84686e2dafe4425")
    version("10.21.00", sha256="2214c270bc39051a3d46ce0d102d72e4741fc05a40b632d6f2b2bfe6e2024768")
    version("10.20.06", sha256="f46ffbba40fa5600b636dc4e81be9dcc5f754eab7ceee1c30a70707252f14222")
    version("10.20.05", sha256="5c756580c5c7d21ff9612cd1faa44cab7c4ce1aacfc2c9a91bdd005af5806709")
    version("10.20.04", sha256="f17e782753291e0ad95000332cfa8258e38969a5f0aa33e62346bb75fa697535")
    version("10.20.03", sha256="5a659d3f97b6dff2cf3fcc1cd00d43bc953c0e9d2d30f2c99843afbf1da64d1c")
    version("10.20.02.02", sha256="a355983fa89f639b97342b87ab5aceef08070c0fdb185f76567ccdc83b680cc0")
    version("10.20.02.01", sha256="42bb4a2004bd08a1ca82291e5d5fadc835f602242049f68044431b3347b0d0ac")
    version("10.20.02", sha256="8d6339b274d984ab58db0a776b11feb0e059d35b358da7ef471d3df34a655653")
    version("10.20.01", sha256="8a913af83881719fac951d398a109d8a2df71608211d3b7433735200a1180f98")
    version("10.20.00", sha256="b58a091e1e9ff35bba295df88fc6671e06b36d1966aa4dfcabad484e0ac71212")
    version("10.09.01.02", sha256="5495e19693945b8f839af8425b6d85502258502908ffb4511b1f60e0adee064d")
    version("10.08.01", sha256="8f4242e514749e5efe32b000a67c4c5460ffd1fb5f16b398684923cdf275fa39")
    version("10.08.00", sha256="c8347226fb1dc88940f54fe9e4e5675f0afada38f1c546cf8e17fee1b7c0af8b")
    version("10.07.05", sha256="20bda4a03c71fb31a719f0dcb61a7a7299f27e6df35f31e107df7a2e0b1a7115")
    version("10.07.04", sha256="13561515da56304c2b1c7fd3473a060b68b2edfbe86fe22648e92aa160f4396b")
    version("10.07.02", sha256="e379b8234b71692f7ca1f3c2a37e2cd1db75f10f4ecdc075927dd2106271041c")
    version("10.06.03", sha256="12fe4d20a69149c77be83fafd46d7f66d431e79ebdbcb2287cedd9c7d814f04d")
    version("10.06.02", sha256="ba918d0c1f4bedc6d019d0dfb06d2706aee34184719fb21308fd1abb0770d241")
    version("10.04.00", sha256="96bb0c265631cbac56583aafea5a8a20d3bc8ba2de7deac356ff7053f6e3cc36")
    version("10.03.00", sha256="3d2ea5a8c88dc21a116bf4b9f556ed6bbe7fe2726bf26d7dd25c097ad94a9ea5")
    version("10.02.03", sha256="3d8aad7e298605a4e0c2a61848d75997d1eda6f027bf91fdb0181b9668daef79")
    version("10.02.00", sha256="0b0fa0a1852ba6894acf27f3c1698238cd6d9a4faf80fcf246b669a7607f8ab5")
    version("10.01.00", sha256="522a2d8ce5c653328f6ad5c88707af91c9dd0b0c3313eb0ab834badad9df1cf2")
    version("10.00.02", sha256="2d0d1d6656021003191b1ab768a6e06c3ffdfd63bc851e77639ebc2cd85cdffe")
    version("09.45.00", sha256="cd4ce594c752b65c506aab29634fe0531df1bba7ef64d74aac96016fdd37b9c1")
    version("09.43.00", sha256="c8a37c9f98cd3c7059ba3a52d5647411c8dfa83f7227d8e4ec0ed4cb43e701f1")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("art")
    depends_on("art-root-io")
    depends_on("artg4tk")
    depends_on("boost+math")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("clhep")
    depends_on("cry")
    depends_on("dk2nudata")
    depends_on("dk2nugenie")
    depends_on("fhicl-cpp")
    depends_on("geant4")
    depends_on("genie")
    depends_on("ifdhc")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("larcore")
    depends_on("lardataalg")
    depends_on("lardataobj")
    depends_on("lardata")
    depends_on("larevt")
    depends_on("larsoft-data")
    depends_on("log4cpp")
    depends_on("marley")
    depends_on("messagefacility")
    depends_on("nufinder")
    depends_on("nug4")
    depends_on("nugen")
    depends_on("nurandom")
    depends_on("nusimdata")
    depends_on("nutools")
    depends_on("ppfx")
    depends_on("range-v3")
    depends_on("root")
    depends_on("sqlite")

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
        env.prepend_path("FW_SEARCH_PATH", prefix.G4)
        env.prepend_path("FW_SEARCH_PATH", prefix.gdml)

    @sanitize_paths
    def setup_run_environment(self, env):
        env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        env.prepend_path("FHICL_FILE_PATH", self.prefix.job)
        env.prepend_path("FW_SEARCH_PATH", self.prefix.G4)
        env.prepend_path("FW_SEARCH_PATH", self.prefix.gdml)
