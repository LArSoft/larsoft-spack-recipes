# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larsoft(CMakePackage, FnalGithubPackage):
    """Software for Liquid Argon time projection chambers"""

    repo = "LArSoft/larsoft"
    git = "https://github.com/%s" % repo
    homepage = "https://larsoft.org"
    version_patterns = ["09.85.00"]

    version("11.02.00", sha256="57f420310b02564b791e6ea996709880a3511234b8a67a3734df5b8901751416")
    version("11.01.00", sha256="4bb920e2b6a17ff5cffbd7ca3c2244c0bc98a205966aebeb6e9c27525fc80f6c")
    version("11.00.00", sha256="439086406e004d3d7bfd8df85d162028fca65c0af4915c3703252173f51a4aed")
    version("10.32.00", sha256="cc4af129b93a42cb9bd36a426f250c809330a7ed8df0471148af5bcba6e9f827")
    version("10.31.00", sha256="054a58ddfa5e4bb43cd5048caf4bb40da15715dbb2a3749fa26c9a468cdc7bb5")
    version("10.30.00", sha256="9345eaebf07812890d713f59a807c75e4c5b48622b947e757c52ce0af11d0a7b")
    version("10.29.00", sha256="ad5aeeeed5f412cd89e46be0f2b17c43a8bbfb861de237004bf8e211adce4edc")
    version("10.28.00", sha256="966abbec4c83ccd1c99e2c327516e860c5d19edff684debe18473434efa0e24d")
    version("10.27.00", sha256="6b8e11052cfd3578a373c50d05c15de419fc66d167afe0e9649ccb8c13dd5afb")
    version("10.26.00", sha256="daad4a68532a97aef6b860c0781453727f162af6a7c64ca0e3f1a467e7fba908")
    version("10.25.00", sha256="5bc8f5b825017504282f517997d394debeeefaecf310a677229be896f0c5470e")
    version("10.24.00", sha256="552654016e7764127ddaaabbf6820d1438140d1a985d2bc0dbcb3f78d5a329a0")
    version("10.23.00", sha256="782f4e96741cad310c5621a223ac79ef7bf489d7bbe1ddf6d133a10a29be0df3")
    version("10.22.00", sha256="b400f35ca0b0046f22921bbe7334f18c0561a054f473aa5881cabc2fad0492d1")
    version("10.21.02", sha256="c2cefe6b40d45c00a72806d412bf97e216ab4e68ea45c9414a75be570d1cb810")
    version("10.21.01", sha256="36a3860f0419e4c320811e3934ecb08ed92470f66a54c8cc07504a6644a49abb")
    version("10.21.00", sha256="f9ebf48e138960d570b69f6be58bf2f4369ad6ba7e70e99bf18357961e4200b9")
    version("10.20.09.04", sha256="e224ba9ecca01ea1a311c93cd438c5b191390e0e206752c38f14c53bb4a96e37")
    version("10.20.09.03", sha256="d9683ce9fc1462a48c82a28002885b9f243225bd02a56f0c0e2bde16fcfbb6eb")
    version("10.20.09.02", sha256="ef5221a0fbad1fccdfdbe1bf901273c1995a35b4ae5de9d653d11e975de96820")
    version("10.20.09.01", sha256="c69882580bc03816ff8ce32aba58b6cac092f15be7c87b25e8db68f05490f154")
    version("10.20.09", sha256="836198dd967f7089032ec49c34dd907dee9321260cd0474b47b004f3f850df36")
    version("10.20.03", sha256="66f24dad9fbd8bf9fd7da6fed7fb471d8dd5a820d95defe0ae11f2a3bb4140de")
    version("10.20.02", sha256="f75f58fff703647c0287901049a1262dfbaa96b80f19c412608b79ee488139b6")
    version("10.20.01", sha256="e971eb57d4f23c4fa7e86bffcadbb287f0a6a081a4c548598728e1b73b9978a6")
    version("10.20.00", sha256="5f039e9f3d94f5e5c4cab9bb557d59ded36e15abc36382418f96c9f7b754aa6b")
    version("10.14.02.06", sha256="0be50772d73b4fb21f31462895a4d89f8ebdff2fa25eb93be759aff15a187d83")
    version("10.14.02.04", sha256="a7a6ce52fb5619ad46ef6f855a423e967a3d45ec4e9ab24e152f6bfa1bb1fa90")
    version("10.14.02.01", sha256="18a61463d8ff4928a1c8d27dbc383630a556f31787b624584ba874e27e31f2d8")
    version("10.14.02", sha256="5e1acc656f72525d65148bb00aed1aaff828ad4218da06d72b0642d4f3ebed3b")
    version("10.12.02", sha256="012e31f5dccbf86ddf062e9e965c3e4289024f62360d0c80797ceeddecc6315a")
    version("10.12.01", sha256="5f14769e8f922098f4252fb76d1a1be854fe44f5becd0b55c78fc20e7be268d3")
    version("10.12.00", sha256="35a3b280c4f7e4d650bd368810dfb218d00d9b7aeab288e5d7ea8929f8b0ac94")
    version("10.11.01", sha256="abbaab4645042743afbb8a393a6d06202028986a1a11465149f026fac3e59865")
    version("10.10.02", sha256="589c8fb41911494a8ebc3179c4610951e1067c6d1fe6e4765de250e6212ab2ed")
    version("10.09.00", sha256="2d2110de35bc8cb53764b2e219c4672473f3893635a09741c5a82b1c59744efb")
    version("10.08.03", sha256="110eeeecb197c2c52b8b1edd0666c3c846d378e173513e6b5b046fc49372725e")
    version("10.06.00.02", sha256="81086dca93b52c54d16d92959e87856ce0938aac9a13445d04ca072b8d94bae8")
    version("10.06.00", sha256="4e475e7af8428f9292d3e0fd5e94e9aabc2574d779c9eae0e908ac43f4f925ea")
    version("10.05.00", sha256="75ab60bd1acaf1da0b74f45e0830a02e183e34fae5958f96c0f022662c30c26e")
    version("10.04.00", sha256="2bf1abd0864dbfdc042eb5e2e7231cbb2241a6c335dd495b53a7d2f914229bcd")
    version("10.03.01", sha256="823a8870a15e910599e79dd071efd470c81d05efbff2ec32bc186d7804fdaa42")
    version("10.03.00", sha256="6048604bc6188283e463deb3f182a52fd96f4fc91e75feca0118330d961bad42")
    version("10.00.03", sha256="34252e8b8f5e5bf2178b9cfa9cf53a4f78d735c9df65166b38dabb269624c4ce")
    version("10.00.01", sha256="e8031eb61d5b7da66d20884cf23f1de007c109ecff28d3e000db8175082ad966")
    version("10.00.00", sha256="02f11cbbd668c801c1e18bc5c796eb5fe6dfef1dcd39f2c77672f468c58b3121")
    version("09.93.00", sha256="71aec2833eb14cea7a75051f2127c9b1af43638b4b0e71c2e3964bdacf2a2c04")
    version("09.91.04.01", sha256="b7aecc79991eea067a09d0f05df00f445280405e4c2a2279afc1cf7392a2f2ed")
    version("09.90.01", sha256="93dd9ac43a6b21b73e59d9c31a59a3c2037a845348cee4c11add74eb01bd76a0")
    version("09.85.00", sha256="f381eab3d94c092ffed7dcdcb0403ebdfe7b51bb27a33b63a9a7b2108acb003c")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")
    variant(
        "eventdisplay",
        default=True,
        description="Include lareventdisplay and root/geant4 with opengl and x.",
    )

    variant(
        "tensorflow",
        default=True,
        description="Build larrecodnn and larsimdnn with larsoft bundle",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("larfinder")
    depends_on("larg4")
    depends_on("larsoft-data")
    depends_on("larana")
    depends_on("larexamples")
    depends_on("larpandora")
    depends_on("larreco")
    depends_on("larsimrad")
    depends_on("larwirecell")

    with when("+eventdisplay"):
        depends_on("larpandoracontent +monitoring")

    with when("~eventdisplay"):
        depends_on("larpandoracontent ~monitoring")

    with when("+tensorflow"):
        depends_on("larrecodnn+tensorflow")
        depends_on("larsimdnn+tensorflow")

    with when("~tensorflow"):
        depends_on("larrecodnn~tensorflow")
        depends_on("larsimdnn~tensorflow")

    def patch(self):
        with when("@:09.90.01.01 ~eventdisplay"):
            filter_file(r"find_package\( *lareventdisplay.*", "", "CMakeLists.txt")

        with when("~tensorflow"):
            filter_file(r"find_package\( *larrecodnn.*", "", "CMakeLists.txt")
            filter_file(r"find_package\( *larsimdnn.*", "", "CMakeLists.txt")

    @run_after("install")
    def rename_bin_python(self):
        os.rename(
            join_path(self.spec.prefix, "bin/python"),
            join_path(self.spec.prefix, "bin/python-scripts"),
        )
