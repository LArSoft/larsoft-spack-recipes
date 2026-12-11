# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack.util.prefix import Prefix
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larpandora(CMakePackage, FnalGithubPackage):
    """Larpandora"""

    repo = "LArSoft/larpandora"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.21.20"]

    version("11.01.00", sha256="e528927eb87c89ca7c3df31d0475ca284a140ecab4fd23e70bb9396d5e96f2af")
    version("11.00.01", sha256="679edaa2827b3f7569d1d1bed06ac2a37518964b1dbf12c6e68245c621ecc704")
    version("11.00.00", sha256="96d20007dc596e34224117525de90db8abb53ba48009f3f14c23f83e9ad092b9")
    version("10.09.01", sha256="bdf5e865db8b453361194996425dd1c0a538f01b1ef831c6fbdaf089a635e9f4")
    version("10.09.00", sha256="bae6f2dac03d391ed0caf6dbf810035e94dda8986c609de576ff845e5fb1e372")
    version("10.08.01", sha256="fa5967ec95b7b4799e79ac2efd110bd006189131f31ba8ed2573306071dc2bd9")
    version("10.08.00", sha256="60844dec7f33b9221510d78d1a1eaab0e4fdfc29a18683e4bebc6f0dbdfc7385")
    version("10.07.00", sha256="18b0aa618b1987314a403be3b2af1f95fc0822c47772abc7b0cec667e49ac082")
    version("10.06.01", sha256="0b50e626b22917b625f97039e420dc106457b87caedc718556bb0ce9c4784899")
    version("10.06.00", sha256="cf4b47f90de37f3327416426e1faa94c47e6b9c25278e515a705aa91b60ac915")
    version("10.05.02", sha256="4b4ffd415dc34b335395cc4d27e78655dd2b8f137b158f30405aa53cca691b99")
    version("10.05.01", sha256="8c15ad637315c01fdf968afbb0b0378605fefe1de038b5a097f3309f06eb3683")
    version("10.05.00", sha256="f6883f5b2b02ca5883f8b959cbbcc6f90d426d648f99b6bd077292a3d911a25f")
    version("10.04.00", sha256="a6fd39c5d6b7f5b48da4dca830b686d03c3462d99668510e7dd3f67d5a69965e")
    version("10.03.01", sha256="ec8690bd012aafc40ceeaa554874fe2ce61ad8bb664908c1ed34e53976ddb725")
    version("10.03.00", sha256="12f546d1bff09b4c3234aca7da66b47591628eb3b3ae98a8b7760b68802aed7e")
    version("10.02.07.02", sha256="39152704ea1b6f430212f7c60403bae6a910adede99a973d82f6484745992582")
    version("10.02.07.01", sha256="680cddf402eee2cc4df04035eed6d68a96c2a9bcf27d6d062c0a4f69e4cedf87")
    version("10.02.07", sha256="c63d639877f273a3aaa2db79b6fa9a4a1a3922e4bacd34585ec72edd1c0016ea")
    version("10.02.03", sha256="2a42f9a5d03221a1bf4990658bcabd70e8b5859e9021f00815d333eef52488bc")
    version("10.02.02", sha256="9741de1214245f990bfd2d3815ab243e92228c71218da06dd93e41ac19d0fa47")
    version("10.02.01", sha256="84ec5762b3cd9f71d282463b7955fd9763cc086ac8cb5d393f6c3603940a6630")
    version("10.02.00", sha256="1f0cdf787501be4c3a962af1335466269611864779ce0d3ced8d893485e39c6f")
    version("10.01.09.05", sha256="006a6e5d0ffc8f4b98a01ac52b279585bd58b978c3caf10314021eb907d4fb8a")
    version("10.01.07", sha256="229083a80712c4df508378379e3ed8a99b3a9546e5024ea912c3095c3c9fe1c4")
    version("10.01.06", sha256="4e1d6e1278f2bda8fcdc8fe2b33eaeec34c893be6340391d145b08254127b62d")
    version("10.01.05", sha256="92769f300e8b6215840848e4ac3b2cc900cabe9b55f5798821ccd73cbd44ba3b")
    version("10.01.04", sha256="f7efe5df61845a28799926bf65cd356d19cc7f35c9a49fd632db376f27225f11")
    version("10.01.03", sha256="a42f22d9d279e9b11308a3c986ae0905d8d1ebde0a574b0e9edc3299e12b5289")
    version("10.01.02", sha256="b90e57be77fcf1bee10ef3eb1ed666b8d8cc99fd13c0105f49a4cbe84d85af3b")
    version("10.01.01", sha256="396db438ba6927694b84d940aa0df3f461cc1564ddfb44e54ca5d497ff809ab9")
    version("10.00.27", sha256="56f15d1014b5d9c6b9babd5eba0a98995d5bdfdbb3db019ef0a2fcb30498b757")
    version("10.00.24", sha256="9331db3a9f9a3ce5ecac08e1ebcd2460faf5fbb76ed6ac0d4e03085e6360ad2d")
    version("10.00.23", sha256="4672613ecc77ccafc9727a60e9a9d428cb88c0f7e6199d5b553fbf5b3d07228d")
    version("10.00.19", sha256="5e6545f40d3b95eb562eaae9953f5826a7a95c03694b6769f77a19fe4ed6ad34")
    version("10.00.18", sha256="2216b7fb87d07f37886185b5e7e2cef004f2cd3e6671a75f4ec2cc8c5470011f")
    version("10.00.10", sha256="07d56719314815a89d320cfb94b48b6cbc9eb426ba937afff16ca490eba49b8a")
    version("10.00.09", sha256="95bfdec4c15fbffbedcd4a317f7bc7a7d07af9054ebc5f5ca956d547186af87e")
    version("10.00.02", sha256="f9b4d96f58a34a4778c665a7ae4e22a42a8952c3b42b565cae0a92c8065a328f")
    version("09.22.15", sha256="23cc678cdeae444dd3b8af9ebb6e1d93e7eb35569723ae6ff2727d438342628b")
    version("09.22.11.01", sha256="fe3a77801433a9740effb134de16387bbe4a3172d197f8d260cf4871e77af81a")
    version(
        "09.22.05.01", sha256="6d63211e74842fe3de783078733092f082df84be7a384b6d17cc42ed61eca33e"
    )
    version("09.22.05", sha256="3c9f4bbbfe7b1653ccf142ee0f5a3437610733bd0efaaf0a413d56f503ae7a5f")
    version("09.21.20", sha256="f1b9e65690eb166264c39bfa74d90288463a279397ed251db0b8462d23c16731")
    version("develop", branch="develop", get_full_repo=True)

    variant("torch", default=True, description="Use LibTorch to build PID+Ivysaurus")
    cxxstd_variant("17", "20", default="20")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("art")
    depends_on("art-root-io")
    depends_on("canvas")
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
    depends_on("larpandoracontent")
    depends_on("larreco")
    depends_on("larsim")
    depends_on("messagefacility")
    depends_on("nusimdata")
    depends_on("pandorasdk")
    depends_on("py-torch", when="+torch")
    depends_on("protobuf")
    depends_on("root")
    depends_on("clhep")
    depends_on("cetmodules")

    patch('10.08.00.patch', when='@10.08.00')

    @property
    def cmake_prefix_paths(self):
        return [self.prefix,
                "{0}/lib/python{1}/site-packages/torch".format(
                self.spec["py-torch"].prefix, self.spec["python"].version.up_to(2))
                ]

    @cmake_preset
    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define_from_variant("LARPANDORA_LIBTORCH", "torch"),
            self.define("IGNORE_ABSOLUTE_TRANSITIVE_DEPENDENCIES", True),
        ]
        if self.spec.satisfies("~torch"):
            args.append(self.define("CMAKE_DISABLE_FIND_PACKAGE_Torch", True))
        return args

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
        env.prepend_path("FW_SEARCH_PATH", self.prefix.scripts)
