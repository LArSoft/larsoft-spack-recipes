# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larpandoracontent(CMakePackage, FnalGithubPackage):
    """Larpandoracontent"""

    repo = "LArSoft/larpandoracontent"
    git = "https://github.com/%s" % repo
    version_patterns = ["v02_07_02", "04.07.01"]

    version("05.10.02", sha256="ce349fb41d21cfdce8f11552e3cc42811961e3384191ad1ad64353a9f866e894")
    version("05.10.01", sha256="40d4274be772002125a213f9079d768ad69eb9bcac646387e059cc1eff28ab89")
    version("05.10.00", sha256="8afa9b17a08cbc238716077aa6e08180a18335aa63cbc0b11d38c4f69716abc1")
    version("05.09.00", sha256="b30fc004dedd4e713df1495b39be020522f68b5452bf98c7a87eab04d61d3a6b")
    version("05.08.00", sha256="2abb44277609d75b3cd238fdd6ebf642ef72e6ccb5c61f46694b8d0cc9a6bf4e")
    version("05.07.00", sha256="33bd32824230d69fb0281d59ad7638f55d0fd2103222b8253dc38c1f8920856d")
    version("05.06.00", sha256="b2314398e052c188da2f602c543997b4d9b4f7f93565b30dcbbaec89e4fee9af")
    version("05.05.00", sha256="29e6af073c58c45a37d946478331c244c826f4cd9f65b4ccaeac5684e0d62c34")
    version("05.04.00", sha256="4fa7b5642d52062e3cfd4ad27265f09c793abfc989ecadf64dac84026c18812f")
    version("05.03.00", sha256="bc493060b46ba0eca535f7f10f686ffad7a6c21ec498aad22bd773accd0bae33")
    version("05.02.01", sha256="2088dd0246bafe21557315501869d3b7ef5d040b1db73946bd8be256bc84cacd")
    version("05.02.00", sha256="4311724d997f4074d54922b028b262eb4cea3f5c8b23aa7d02a9994085fde74b")
    version("05.01.00.01", sha256="818a80e43c57c82be9370c1c1fe87739f7332f3835ecd6d62d95b416af5c806e")
    version("05.01.00", sha256="4d74470708df8be585bdda72a13a6e596c8b44157a7748234f6561446543ce6e")
    version("05.00.00", sha256="bee6653786cc0f02c570b44ab6f9c419a1976b15323165b804bb2e056a8db0ce")
    version("04.19.05", sha256="f63a25e6b3e7864dada094cb5b64238cb4af97983f3607273ecf18f23bca5662")
    version("04.19.03", sha256="6d71d82a2da30542bd9d551a159f9d74e29c3539c0ca7dcd408e96478d87b636")
    version("04.19.02", sha256="fc24b162af4d24d093df92c2e973c15af91473c13c0b6ba3f9f3a98dfc9777f9")
    version("04.19.01", sha256="e33b2d047f660fca892d6d28d2fe93ffe0c29a37b52e9fa8fcef8d6f6a875eae")
    version("04.17.03", sha256="ca7db0c608533a862ef97af2e2d0f8a70efb6e48407c0edc11ad9158c0abffc8")
    version("04.17.02", sha256="809fac52d36d30657a8bdfc6d115f248c3b03c18765668b71d0116c4aa771d05")
    version("04.17.01", sha256="657da1882349531dc6ac2d0f40ca0345d5e814944641ee2fa36f839f6e9095d2")
    version("04.07.01", sha256="1b44941f50e36dda8aadcf5fddcd3489db4cf42912cc07821541382e8f7fd35c")
    version("04.16.00", sha256="ef8beb85e4beb8d4066c09d360ec9096859998d3bbb440990a9962d931853b4e")
    version("04.15.02", sha256="aefc886ab43ccc4631ff67fc29fc69cc55ff4165d1eb2c590545ce0d81275fb4")
    version("04.15.01", sha256="a0d89e0a163f600a0646e9db9a2b04363467d8e6a955eb5e894fc3f65285b5ca")
    version("04.15.00", sha256="144e40248e9826b093eebf0ebad990f1bb3e37f25e6a4678ace9c05f30a82d7e")
    version("04.14.01", sha256="4e9565801dc780c7da7ea09194c71ce31822211bd67fa58ff07eecf2789ea921")
    version("04.12.00", sha256="eb2490808f88fdb0934b7725b6baef8ca04bced5e27d6adc47e3b5497b6d9dbb")
    version("04.11.02", sha256="9188a37a011bc2984597621cf08e747495a08acc29856de7d135adad5e446223")
    version("04.10.00", sha256="6d09505f29835dd6f1c994491a67f4f04f06a5eb7724c9fe4f5364d2ff28ec32")
    version("04.08.01", sha256="9f46fc1183d0828f064a4ad1ab0cf6ef4b317d306920c83aa11f9a90bc45a48d")
    version("develop", branch="develop", get_full_repo=True)


    cxxstd_variant("17", "20", default="20")

    variant("monitoring", default=True, description="Enable PandoraMonitoring when building.")
    variant("torch", default=True, description="Use LibTorch to build LArDLContent")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("eigen@:3.4")
    depends_on("pandoramonitoring", when="+monitoring")
    depends_on("pandorasdk")
    depends_on("pandorapfa")
    depends_on("py-torch", when="+torch")

    def patch(self):
        filter_file(r"set\(PANDORA_MONITORING TRUE\)", "", "CMakeLists.txt")

        if self.spec.satisfies("@:04 ~monitoring"):
            filter_file(
                r"(PandoraPFA::PandoraMonitoring|MONITORING)",
                "",
                "larpandoracontent/CMakeLists.txt",
            )

    @cmake_preset
    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("CMAKE_MODULE_PATH", f"{self.spec['pandorasdk'].prefix}/cmakemodules"),
            self.define_from_variant("PANDORA_MONITORING", "monitoring"),
            self.define_from_variant("PANDORA_LIBTORCH", "torch"),
        ]
        if self.spec.satisfies("~torch"):
            args.append(self.define("CMAKE_DISABLE_FIND_PACKAGE_Torch", True))

        return args

    @property
    def cmake_prefix_paths(self):
        return [self.prefix,
                "{0}/lib/python{1}/site-packages/torch".format(
                    self.spec["py-torch"].prefix, self.spec["python"].version.up_to(2))
                ]
