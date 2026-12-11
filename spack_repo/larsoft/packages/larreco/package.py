# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack.util.prefix import Prefix
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larreco(CMakePackage, FnalGithubPackage):
    """Larreco"""

    repo = "LArSoft/larreco"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.23.09"]

    version("11.00.02", sha256="f2b7db3970bbd3f3950059cb46f5995f37eb619685f5c9a9fa3042fb590d1b74")
    version("11.00.01", sha256="0e92ff311414339b7f6d99ef2bc504c9610941a39f11009883994004d23e6b37")
    version("11.00.00", sha256="62c3fa74b729dcc4241014cdb7bb1abc95199444e869a9885ba71cb56e23876e")
    version("10.08.01", sha256="0a6fcdc18cc9b97913459f48f3aecfbdf9644898ce4c0f0a6a2e3343c904dff4")
    version("10.08.00", sha256="eb9a82a5573836f00c41538df71495860bfb88343b30350afe36872c222d636e")
    version("10.07.03", sha256="c21088175313bd9b00cff0a54796c3137e61abe628f20f7658d660663028d096")
    version("10.07.02", sha256="6a9fe06da1753d0846098408bafdaceb85f701409db2fbbefdac9274ac2d2523")
    version("10.07.01", sha256="b18726feac3dc4628a22eb0e90ca5cc3745a465e2d8fa06a17c1b7783c25b971")
    version("10.07.00", sha256="c77c62af0f7c82212a0267d948b943e00131c23a18a92320772b0f05b19394c5")
    version("10.06.11", sha256="1d82ee08d9770e766e77a314c43a3731e2a7de304d81621c4c2809743675a363")
    version("10.06.10", sha256="61e8a0fee9bf351e632fa3b1eb19592130aa3301d5552111008d9f0c2a5aacc5")
    version("10.06.09", sha256="cfad10cfcfc55561bb2f293e5e9f18ccfd82095dc0f0e135f36e10f95db8332c")
    version("10.06.08", sha256="b73729bf6c8686da6ee8674f3e29b25ce8c05a41716175f7af8f04f5141830a2")
    version("10.06.07", sha256="0bba5f6fcf2395cb0a56f07a41007fbc7f377a6a03e092253b3d662c721e4b18")
    version("10.06.06", sha256="1990cfb76158f367d94320c5a7b761bc733bc889c568d3fb93785d9bd169094b")
    version("10.06.05", sha256="9609a532021533c499d710755e3a25562a8ecfcb566e26f88c3bd44d5b64ff66")
    version("10.06.04.02", sha256="39ccc9dc29fb36a436741caa0941d0b6d60d81801a739e799da60d161951a7cf")
    version("10.06.04.01", sha256="81580d1ced720155cf03f6ca367e5904e8e2d3fee096f2c7fb49c1178b116e0b")
    version("10.06.04", sha256="9bd452ea5b4f7a914e9a6778ea66923e61ab4e1cd66ef16a059330eb5a192bdf")
    version("10.06.02", sha256="347ea304ac11753bd95e4fa32826d81d9a91b37e11cc23f6a60e136f1180be66")
    version("10.06.01", sha256="cbc989e0fb29c2910ea66ce52ce956b5bf5721564e20756da80731946b5ec47e")
    version("10.06.00", sha256="b2668fa57cb0d4d2910d777b34490ccc135f3d96b0aba1b64e4e7a9c86865da3")
    version("10.03.03.02", sha256="08504221ae1ebad2d1bb9c0cb5644b22267b5da1d7131fe82098c22b0ea5e626")
    version("10.02.09", sha256="f5f03add315200bdfa01038aa5e0a23f56b85b93e9bde52e9d607dea1eca8aa0") 
    version("10.02.08", sha256="c0ce9de57e5da4d8276c0f05e10bd03a19aaa5b2c0d535d36d9dbe44c1b59580")
    version("10.02.07", sha256="a5a803d6ab79485aa99dceef438effad732b02d1a4b905b93f15ae4d333044d5")
    version("10.02.06", sha256="021adc3e560137522fa78f3418b3187cd8372ac6de50f91da8247345cf5d222f")
    version("10.02.03", sha256="11d629664e18215ccf91a3aeae6929181052fd7830680eaa806f5fa1d95904b2")
    version("10.02.00", sha256="8d4fbc2baec196053c621578e787fbe6b0b315b4ee2bb6f8cb6b8f9b565ff4ea")
    version("10.01.16", sha256="80b8684e5c806527ef38081001eef1e290811cea1d0b70636fd5ba0f903ace6a")
    version("10.01.12", sha256="c6dfdcfd9e769a307d9f68b13689a4dbb5e22ebe76807a4192425b61c65eb128")
    version("10.01.11", sha256="31364f55fc4a46f090e1013d1c39508a9015b50346d437453e44bb30c513b323")
    version("10.01.10", sha256="89fbc80abb7c761ccc67f59b5fd2b91ba678d2e9a6effdfa4f3e7d654b6cca20")
    version("10.01.04", sha256="a6762f9410d2ff288f56b1e106abe0aec88ef2c75f11c97bcc6dcc6826ac8f33")
    version("10.01.03", sha256="4ba539763f2a182b056c5f23ab2c27bbb79bb4f8f57c8ba0424ff298ee581ccd")
    version("10.00.02", sha256="0502b61c043efff8519787c411d15fc57a4bda66b7f50dc355e01fd1584e45d9")
    version("09.26.01", sha256="9b291a4e52e042bfb5714ae4428cc35454a9ce2733615db682f876e20c1934ff")
    version("09.25.00", sha256="cae4f414b02a61d2cc0e1f915f71c0a6337418737e2939be0d01df931e73bc77")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("art")
    depends_on("art-root-io")
    depends_on("boost")
    depends_on("canvas-root-io", when="@:09.25.00.01")
    depends_on("cetlib-except")
    depends_on("cetlib")
    depends_on("clhep")
    depends_on("eigen")
    depends_on("fhicl-cpp")
    depends_on("geant4")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("larcore")
    depends_on("lardataalg")
    depends_on("lardataobj")
    depends_on("lardata")
    depends_on("larsim")
    depends_on("larvecutils")
    depends_on("messagefacility")
    depends_on("nug4")
    depends_on("nurandom")
    depends_on("nusimdata")
    depends_on("range-v3")
    depends_on("root+tmva")
    depends_on("rstartree")
    depends_on("tbb@:2021")

    patch('09.25.00.patch', when='@09.25.00')
    patch('11.0.0.patch', when='@11.00.00')

    @cmake_preset
    def cmake_args(self):
        return [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("IGNORE_ABSOLUTE_TRANSITIVE_DEPENDENCIES", True),
            self.define("RStarTree_INCLUDE_DIR", self.spec["rstartree"].prefix.include),
        ]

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
