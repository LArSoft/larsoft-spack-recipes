# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larwirecell(CMakePackage, FnalGithubPackage):
    """Larwirecell"""

    repo = "LArSoft/larwirecell"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.18.00"]

    version("11.01.01", sha256="eb9eee36e8bf7f1581b4a2ca9987f4da06e1cc658464dad6f74bb7a3266cda2b")
    version("11.01.00", sha256="2c38548af38bd42fd4f16ebb67f72c3fea7a7841f807c1a1ce6cf4a708436419")
    version("11.00.00", sha256="8fc252eb951bdf3a92062f859e9a20c600b8ca119f7ab8ed782c114d14ab1078")
    version("10.04.09", sha256="6beb579fda0982d8b6b6b04b0647409a5448343160f744e110be67e0f01d17fa")
    version("10.04.08", sha256="5da8b539342b08ed916b84c717aa36ea16a8d280d3061292de296096b20a353d")
    version("10.04.07", sha256="1f62b6dfcf365330941eb6e03f4cf271fb4470c65c73848b8cb59c321933eef9")
    version("10.04.06", sha256="680690541a2dba3f0cc9a19d89de98c3903f2100b64b9530d4ef608ec2662ae6")
    version("10.04.05", sha256="b2a314a6c5a1d167c201d98c824ab60660edae99c7d82c0b091cfc0196002e5f")
    version("10.04.04", sha256="f25370d019df440786e9cb9db0d974241ff2e37ec361c8700c342389d3a29678")
    version("10.04.03", sha256="87614353644a599da6e62af0c558300714a30c13b5ff061071b3c9dfb3762c95")
    version("10.04.02", sha256="5248229883aeefbfaa82c08f6869004064e56dd79409154dab5efd482a2f0919")
    version("10.04.01", sha256="398cb3211bdc5be4c5ff74b97282f8bcd2cba4e08b740fb82a04627f2c23b160")
    version("10.04.00", sha256="5940eafe68967f5df3324672e99be0c83abadb11c74df944ec574b08caa96121")
    version("10.03.09", sha256="688ebcf7fa5567eec64d8bac5b5c31c930415be6bdbcfffad8962089d815f300")
    version("10.03.08", sha256="6c24d4079d9a08f88c226540e90aa6150ccd3109c12e0cb63ad4130ed2fb6ec1")
    version("10.03.07", sha256="9567b4870f5e64af5eb733b0f6099c97746ea0772124518768e4556843634324")
    version("10.03.06", sha256="03ca64f562f7ce97ad725d8ad64285fc301773f6304a696b994e66cf97431d6d")
    version("10.03.05.04", sha256="5974980f93482a7d62c6663919750d8dd2f3d663c7c802712b1d280c5f6cc197")
    version("10.03.05.03", sha256="568404f259769bb57002545628cf51a8b371b32adfe3351719c0fb356935dd17")
    version("10.03.05.02", sha256="baf546ce0b99b5f95b026e7a9cb67895d91c8ceb69be30ef473c38275bda9f99")
    version("10.03.05.01", sha256="03ae5111ed9f27cd2524db8955eaf85d0ba9b00f1263e0de9719566eb441470d")
    version("10.03.05", sha256="d803a6d21900c78e54c4c6677f693dfc778a1be530f600937317d931476dcdfd")
    version("10.03.02", sha256="8ef360d2b0dd6974719d8c33d415f441075b2ccd3cc66cbeec03b50ff7dead2b")
    version("10.03.01", sha256="083378d68fca774f7b49c1e6e7279bef5259175a10d6bed45abc5eaf94f4501a")
    version("10.03.00", sha256="2961fc6d6bb47c6a906a80200899a521cd222b8cb4f0c778f00d3504c7f920a0")
    version("10.01.26.03", sha256="96f76a1f03c4eb46021f6e1ff8f98ac443112a745cffd919c8902af7fb8611dd")
    version("10.01.24", sha256="b1d1fdd41fb011ac0d5b09e15c2c84feb62188468821549b67c059c3a44ae326")
    version("10.01.23", sha256="035dc428b11993f76192028e820a2b654c8d0aaece532c54891da7535893dd9b")
    version("10.01.22", sha256="d58daf6b9506bbe787f73d08d2996a9b246b027bffaffc2382e10e64f6f46b92")
    version("10.01.21", sha256="a1272fb2047236301c5048a3002ca0d71225637e205a07aef0bcb9ef753bb3ca")
    version("10.01.19", sha256="bcc3c3cdb9f7111186239431da6442461b833a0139542251813d50cbef575331")
    version("10.01.16", sha256="37182e80344a4811e91a2dea247d3dc2ab67e132791d8cc70ffc74758e4e8336")
    version("10.01.15", sha256="75339ec93e2357691a44032a7afabaaaadfb4cbc49f5c84634f453a61abd23be")
    version("10.01.10.02", sha256="c3af070cef5939e292b368b80b8dbd9a6cb578b613387b493b5b9e69a9e70795")
    version("10.01.10", sha256="a8342af4db82e4615ae1347c9371b816362edc8181044e3e6e72164b2b97cc3f")
    version("10.01.09", sha256="8507d5ca127a614022a705a2df217a680c734430debd2411f813e82b617b479a")
    version("10.01.08", sha256="f9dfcb086237ef6d6378aa296e25adf7ca003f57303f82863ea853b37e3d90e7")
    version("10.01.02", sha256="1315701d1213938e157b8bf00adfa2d9882a48e281d52df887cbefbc90a04fdc")
    version("10.01.01", sha256="4afa459ee835136a6136a06c989dc442f2a767651a4ca76e0114dd155f35c222")
    version("10.01.00", sha256="ff47c0d6669682776461a36dec4b0831cf253cb0187e31ada21f8e61b06475a8")
    version("10.00.02", sha256="e7b25de4ae4d7e3c1728d81b15d2c1b2d8bdde515576580c20c9954c38c6f014")
    version("09.18.08", sha256="abcbc8df882045a0bb1f851a279c32c8efb9f4f6c2d5901a89c17fdc0b9ca230")
    version("09.18.04", sha256="f932e70776681fb75ca39e9e2cc709321ca5689a3bbfc229c1b67921c6e585b9")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")

    patch('v10.00.02.patch', when="@10.00.02")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("art")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("larcore")
    depends_on("lardataalg", when="@:09.18.04")
    depends_on("lardata")
    depends_on("larevt")
    depends_on("larsim")
    depends_on("root")
    depends_on("wire-cell-toolkit+cppjsonnet", when="@:10.03.06")
    depends_on("wire-cell-toolkit@0.37.0:", when="@10.03.07:")
    depends_on("wire-cell-toolkit+root+torch")

    # Dependencies for FindWireCell.cmake module
    depends_on("boost")
    depends_on("eigen")
    depends_on("jsoncpp")
    depends_on("jsonnet")
    depends_on("spdlog")
    depends_on("tbb")
    depends_on("hdf5")

    def patch(self):
        filter_file(r"list\(TRANSFORM _fwc_deps APPEND _FOUND", "", "Modules/FindWireCell.cmake")
        filter_file(
            r"OUTPUT_VARIABLE _fwc_fphsa_extra_required_vars\)",
            'set(_fwc_fphsa_extra_required_vars "")',
            "Modules/FindWireCell.cmake",
        )
        filter_file(r"Boost::stacktrace_basic", "", "Modules/FindWireCell.cmake")
        filter_file(
            r" set\(_fwc_fphsa_extra_args",
            ' STRING(REPLACE ";" " " _fwc_missing_deps_str "missing dependencies: ${_fwc_missing_deps}")\n    set(_fwc_fphsa_extra_args',
            "Modules/FindWireCell.cmake",
        )
        filter_file(
            r'REASON_FAILURE_MESSAGE "missing dependencies: \$\{_fwc_missing_deps\}"',
            'REASON_FAILURE_MESSAGE "missing dependencies: ${_fwc_missing_deps_str}"',
            "Modules/FindWireCell.cmake",
        )
        filter_file(
            r"find_package\(art ",
            "find_package(Boost COMPONENTS graph date_time exception filesystem iostreams stacktrace_basic)\nfind_package(art ",
            "CMakeLists.txt",
        )

    @cmake_preset
    def cmake_args(self):
        return [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("IGNORE_ABSOLUTE_TRANSITIVE_DEPENDENCIES", True),
            self.define("jsoncpp_DIR", self.spec["jsoncpp"].prefix)
        ]

    @sanitize_paths
    def setup_run_environment(self, env):
        env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        env.prepend_path("FHICL_FILE_PATH", self.prefix.fcl)
