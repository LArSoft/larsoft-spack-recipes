# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack.util.prefix import Prefix
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larexamples(CMakePackage, FnalGithubPackage):
    """Larexamples"""

    repo = "LArSoft/larexamples"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.08.18"]

    version("11.00.02", sha256="54c3edd5f4bc7307213356b4eaebfa5f1fc4e8420ef72cd2159dbf06c1ec1711")
    version("11.00.01", sha256="c3bfa6d7407e99338ffb72f622b83690116b24c128ed39868e460c7220d9483d")
    version("11.00.00", sha256="4c9cfea2aa28aa3da2a29a02d89669f725d485190c027a54a69ea645a5a494bb")
    version("10.02.12", sha256="8c0612417672a77fa48e8495293175db087397ae93cfb02fc60150515e92cb13")
    version("10.02.11", sha256="ffb74f8a5fe1d5d2d28c2250030e594fb5aedf818025ffe40a7834ab46710814")
    version("10.02.10", sha256="999a8c85669abb8d6e51a321d276e42775047562ecee5705dd82094bb925745a")
    version("10.02.09", sha256="2285bc774ffb8b5db3fd3a2fc40585867f98543ef97b3f3b38c0c0682e8e690d")
    version("10.02.08", sha256="c0b602b32d1e5e1b9db7cc7a6ddd4997e98dbb4c0ccc4abfdf254a778730bd30")
    version("10.02.07", sha256="9928ea12f1f1a69f3afae12b2453300a656fd9c6318141472ca78867b8c44beb")
    version("10.02.06", sha256="2025dd206b7acc1e93bb4e92c513e9ae30e71abc0831de4d766245b55989e649")
    version("10.02.05", sha256="2e0c569938cbdc2cc7c4df9c353ba8175b13489bb3c030efd77fdabb6014eadb")
    version("10.02.04", sha256="37fb7a9e7a2016ce386b2e0cf85f036be55b2a69736dc99f4cf46ceedf140486")
    version("10.02.03", sha256="3f7decb933597654ceed83b667b57bdaca03a33df25d3f2defc816389b1265b5")
    version("10.02.02", sha256="437738b430977a40348c784f1fa8a1af8ffdb47a904051941be16961df3cb08f")
    version("10.02.01", sha256="649e8eabde9f3ed935ae66b9d7aaae03fe890d8f8ad06287d8bf15aee7ceaaa0")
    version("10.02.00", sha256="2e3fa469f42adab1d65178186a5337926fef9876096d59da7ea1ddafa6a26345")
    version("10.01.02.02", sha256="74357d365db14d9e7be69d34044c1c30ee0d7413cbb9112bb0dca0a857b9dc58")
    version("10.01.02.01", sha256="1b162af567494f43e41f5a6d6a004d79673e1b297d6a54e323c2c3252b747ef9")
    version("10.01.02", sha256="97836a4d2a365fea284779b406ad46bfb929d58b0ce33c377c84c21b926e4106")
    version("10.01.01", sha256="7802b1b7a130a0fd41b4c1479d688dd8eb77032cb1915eb76e66f97009ddd4d8")
    version("10.01.00", sha256="d58bcbac42d4543b9c1347ae727ddcb301e878538b215726d8a4c7e5771a036f")
    version("10.00.27.02", sha256="f26af5af3fb13cdfac15a6fe3913fcc615cb0dcc9c6bcce05063f9be67e9706d")
    version("10.00.25", sha256="8394b935b55827cc88641ef264dd72a34bd68b544146317d45381cb1110eadf9") 
    version("10.00.24", sha256="fdee1a6e7af5ed28d164d56cc1c82685d197e94f89d2e8d5f5445eee07ecefb4")
    version("10.00.23", sha256="81cfc81c2493a731d783ecfd1c45c1e0e3519437ad065f74e0a9037dd127bafb")
    version("10.00.22", sha256="9bc1839808c76c47de5d3ed70a7bf391a63bd37ee4850b3dc41a39cddb76b32f")
    version("10.00.20", sha256="4f2a73a1f921a939d36c7a0f7ed2a5a3fd019719d2875e5a2567f51ad280cdc5")
    version("10.00.17", sha256="2f86f99627cd2abfa12756670306dafe637b932ebfe347b1a83cf91fa6b810be")
    version("10.00.16", sha256="0bacbdd35c67acaaa9c22bc259e8567c52866f5ef9fdfc9ad19a8d8a8d4adce9")
    version("10.00.12", sha256="4e1e2b3c9eb82076d73f1bb0ca92540085a1ca8f898d5b4333770a7ad1fdef59")
    version("10.00.11", sha256="bae9aa81b2d3fd17b07bcbab7561a29b6850ec7711f95f9b3a1b732c617e55e6")
    version("10.00.10", sha256="a8fdd6852ec62be0474b51c629c96fa5ef13481c733812e299c39665f7fa86d6")
    version("10.00.06", sha256="0ee35d7e5c4cd5d7dc32d208ca714eb243102a655168ac71932549f4fdc67607")
    version("10.00.05", sha256="3e516bfeb580b5d073db2b9a26003a7378a76265f5c3f7fe3bb7f8e4e35f947e")
    version("10.00.02", sha256="39e801277d747cf26241c8f5abfa184577e09b1dd72ed704b77fcba865246fc6")
    version("09.09.11", sha256="a5801b1e452fc873ab5a115897f6489e786edbbbd3366242b1c523254bd484f6")
    version("09.09.05", sha256="a57de45e38b91252c42592f179355420c642cfb5af6bfeecd336bb1abde5ac9c")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")
    depends_on("larsoft-data", type=("build", "test"))

    depends_on("art")
    depends_on("art-root-io")
    depends_on("boost+test")
    depends_on("canvas")
    depends_on("canvas-root-io")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("fhicl-cpp")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("larcore")
    depends_on("lardataobj")
    depends_on("lardata")
    depends_on("larsim")
    depends_on("messagefacility")
    depends_on("nusimdata")
    depends_on("root")

    def patch(self):
        files = ["test/Algorithms/TotallyCheatTracks/CMakeLists.txt",
             "larexamples/AnalysisExample/CMakeLists.txt",
             "larexamples/Algorithms/TotallyCheatTracks/CheatTrackData/CMakeLists.txt",
             "larexamples/Algorithms/TotallyCheatTracks/CMakeLists.txt"]
        for file in files:
            filter_file("nusimdata::SimulationBase", "nusimdata::SimulationBase dk2nu::Tree", file)

    @cmake_preset
    def cmake_args(self):
        return [self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd")]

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
