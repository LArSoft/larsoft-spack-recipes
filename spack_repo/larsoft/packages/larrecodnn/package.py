# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Larrecodnn(CMakePackage, FnalGithubPackage):
    """Larrecodnn"""

    repo = "LArSoft/larrecodnn"
    git = "https://github.com/%s" % repo
    version_patterns = ["v09_00_00", "09.21.21"]

    version("11.00.02", sha256="95b8953822e3a94f16240a34cf958eef649d360ca68261aeb4bf981d05cb0ba1")
    version("11.00.01", sha256="d9ec90b55611e84644fe115e64ad3b36e17b5fd33dc59f58867634d70d8d3275")
    version("11.00.00", sha256="bd62629ea63935de5fa2992426c81e03613234e316c452b65a8bb2eb3b151ac1")
    version("10.05.09", sha256="0c42a355c4d18381e58b9a6ef6eda40f12e4a1ba5947b2009e5751f9e518df3c")
    version("10.05.08", sha256="7f918bd51a6a1fb5968a4e5fdb400dd407b711451a2c70358d93a379f7f4507b")
    version("10.05.07", sha256="f4ebd776c5e7327ff642fad8c4f825c3aa439d75ac9a533a1cda5ad7d882d049")
    version("10.05.06", sha256="4e3aeeb7849fc0d6b58369a287c9b593e1a8edb3d374e95c637f2075fba785e6")
    version("10.05.05", sha256="2ddb219c4d11d1ca633fe5504ffac59bbe50e4f6a93154a87508546cef8d3c35")
    version("10.05.04", sha256="56d2a08efabbd4ee976f1c651e5056e704091a45a6c3c1854eda5ffb6510f900")
    version("10.05.03", sha256="3d5ba01d223c96726ee5c177bbb20e8255979c4244758e0eee86661c3f4e81ee")
    version("10.05.02", sha256="79d99def5fb20fd0e7323af2108a1d2c84dae95e13cc1e5af4a38e6b1c582a63")
    version("10.05.01", sha256="d2e563f39c06420c92576ab0ffe4403caa5da3a1bf3e276eb42ca0808c9fd236")
    version("10.05.00", sha256="9a1b723845d826db72ec27cb4d906ed33f4432f5ccfbc01b3ef24dc353ed4c27")
    version("10.04.00", sha256="ace1f3fd847dc3c9fa0154633217d700e0104a3d491d284d9fa5028c0724f17a")
    version("10.03.07", sha256="dd0a68525c8af32f8734ca970c17297c8f37bc1e7cc52bff02668e51340e0f4b")
    version("10.03.06", sha256="43413959ed672d74335d8b4ee10488a72a837334d951b2ed41fcba20b3518cb0")
    version("10.03.05.02", sha256="dfccc393bd0a77be32970e4d12c62414cb0858ba20c33ebc2893469db7b82cd7")
    version("10.03.05.01", sha256="b09979ebec8b25f384f943513b96e6867f70ed8b9e3c32a0bbe081b24d4d642d")
    version("10.03.05", sha256="8a437f96d9b7c9a2cf988e883a2582e1c795ef7041cf4ff5f3082f602df363e9")
    version("10.03.02", sha256="6b31842b21f40db73d6d1f8fec08478a21c3c7e0fae434799133061ed10ca2ad")
    version("10.03.01", sha256="91f38f56176737e882202e8b389d0cbe4631c4a03acaeda3fbd7e590d1ed7ef4")
    version("10.03.00", sha256="24a17099162f1677ecafa1b5021229abb3314102b7b838e451cc8f525f65df5c")
    version("10.02.03.02", sha256="381c058e3f41f75ccb452f2c7327e974174a2940cf75b2536a6278f159035159")
    version("10.01.24", sha256="9b51e854e7c3eb5070c08980ae2d93e3c775a7aa6af5ea578d627a2fd8fa8eed")
    version("10.01.23", sha256="5767df953821fb021a9a740d6aa347920fbd7c178c5163a9e2e17c95666dc88d")
    version("10.01.22", sha256="e27a4455c554414131168901b1e1bd1627acb1ba7dc8a6a2ae74aca6256c24e0")
    version("10.01.21", sha256="b00527da9bb6d1493f97ff5347029aa49b1e0d4f987bd812a8b303750f37feed")
    version("10.01.18", sha256="d713f6e34f69bd57a9a678e87330c919416ae0cc42fd4ba56eae2425eab205f0")
    version("10.01.15", sha256="75101a745eb655ad1f88ba0b5f112d12454911501b24f210a038b295368697e5")
    version("10.01.14", sha256="32d3e1fc865b22ce0c2c3a8e869c9fef51baf615a78b4e3461b5923395c80c90")
    version("10.01.10", sha256="86a54b2cdf067a5bcf4e494c2be1162d1e8aa6f58ea37a446962792bc962d334")
    version("10.01.09", sha256="5926ed8f470271c5e18bddfb0added760fb69eb651f549e2e46622c95506fc37")
    version("10.01.08", sha256="71f6f923bc20f66844f73dc8bee7cb0946b96c846c84af6ff1d630df1d47b660")
    version("10.01.02", sha256="85de7f26a0da870454f4d433e37629a250af3b35feba8b4c7f3da6aa9eab3ea5")
    version("10.01.01", sha256="683bd8bbf251f8f31774edc976331f585dfb7c0089a280ce00c531cc4ecb4eb5")
    version("10.00.03", sha256="8b6f1e617c5a7f4525f74b32a5f7551b84ab806ab00d7e9773954d57ec5b8228")
    version("09.23.09", sha256="27ebf2bfe36004632153dd6475bc982096499ae268502d5cb74fbb996fddeeed")
    version("09.23.00", sha256="cbf64222f14879cda5eaa2adb7ed8c07bef82afd86a3925b31cc1719fd17e236")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="20")
    variant(
        "tensorflow",
        default=True,
        description="Include py-tensorflow",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")
    depends_on("larfinder", type="build")

    depends_on("art")
    depends_on("art-root-io")
    depends_on("canvas")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("clhep")
    depends_on("delaunator-cpp")
    depends_on("hdf5")
    depends_on("hep-hpc")
    depends_on("hep-hpc@0_15_00:", when="@10.03.05:")
    depends_on("larcore")
    depends_on("larcorealg")
    depends_on("larcoreobj")
    depends_on("lardataobj")
    depends_on("lardata")
    depends_on("larevt")
    depends_on("larreco")
    depends_on("larsim")
    depends_on("messagefacility")
    depends_on("nurandom")
    depends_on("nusimdata")
    depends_on("py-tensorflow", when="+tensorflow")
    depends_on("grpc", when="+tensorflow")
    depends_on("py-torch")
    depends_on("protobuf")
    depends_on("torch-scatter")
    depends_on("root")
    depends_on("tbb")
    depends_on("triton")
    depends_on("zlib-api")

    def patch(self):
        filter_file("LANGUAGES CXX", "LANGUAGES CXX C", "CMakeLists.txt")
        if '+tensorflow' in self.spec:
            filter_file("find_package\(TensorFlow 2.6.0 QUIET EXPORT\)",
                    'list(APPEND CMAKE_FIND_LIBRARY_SUFFIXES ".so.2")\nfind_package(TensorFlow 2.6.0 REQUIRED EXPORT)',
                    "CMakeLists.txt"
                    )
            filter_file('#include "tensorflow/cc/saved_model/tag_constants.h"',
                        '#include "tensorflow/cc/saved_model/bundle_v2.h"\n#include "tensorflow/cc/saved_model/constants.h"\n#include "tensorflow/cc/saved_model/loader.h"',
                        "larrecodnn/ImagePatternAlgs/Tensorflow/TF/tf_graph.cc",
                        )
            filter_file("{tensorflow::kSavedModelTagServe},",
                        "{},",
                        "larrecodnn/ImagePatternAlgs/Tensorflow/TF/tf_graph.cc",
                        )

        #Take TorchScatter out of all link lists
        filter_file("TorchScatter::TorchScatter",
                    "#TorchScatter::TorchScatter",
                    "larrecodnn/NuGraph/CMakeLists.txt",
                    )
        # but put it back for NuGraphInference
        filter_file("IMPL_TARGET_VAR NuGraphInference_module",
                    "TorchScatter::TorchScatter\nIMPL_TARGET_VAR NuGraphInference_module",
                    "larrecodnn/NuGraph/CMakeLists.txt",
                    )
        # add extra warning skip for larrecodnn/ImageMaker
        filter_file("-Wno-stringop-overread",
                    "-Wno-stringop-overread;-Wno-stringop-overflow",
                    "larrecodnn/ImageMaker/CMakeLists.txt",
                   )
        # remove reference to gRPC::grpc
        if "^grpc" not in self.spec:
            for f in ['larrecodnn/ImagePatternAlgs/NuSonic/Triton/CMakeLists.txt',
                      'larrecodnn/ImagePatternAlgs/Triton/Tools/CMakeLists.txt',
                      'larrecodnn/NuGraph/CMakeLists.txt']:
                filter_file("gRPC::grpc", "", f)
                filter_file("# Should be a transitive \(INTERFACE\) dependency of TritonClient::grpcclient", "", f)
            filter_file("find_package\(gRPC REQUIRED EXPORT\)",
                        "find_package(gRPC QUIET EXPORT)",
                        "CMakeLists.txt"
                        )
        if "^protobuf" not in self.spec:
            filter_file("find_package\(Protobuf REQUIRED EXPORT\)",
                        "find_package(Protobuf QUITE EXPORT)",
                        "CMakeLists.txt"
                        )


    @cmake_preset
    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define(
                "DELAUNATOR_INC",
                self.spec["delaunator-cpp"].prefix.include
            ),
        ]
        return args

    @property
    def cmake_prefix_paths(self):
        prefixes=[self.prefix,
                "{0}/lib/python{1}/site-packages/torch".format(
                self.spec["py-torch"].prefix, self.spec["python"].version.up_to(2))
                ]
        if "^grpc" in self.spec:
            prefixes.append(self.spec["grpc"].prefix)
        if "^protobuf" in self.spec:
            prefixes.append(self.spec["protobuf"].prefix)
        return prefixes

    def setup_build_environment(self, env):
        env.set("TRITON_DIR", self.spec["triton"].prefix.lib)

    def setup_build_environment(self, env):
        env.set("TRITON_DIR", self.spec["triton"].prefix.lib)
        if "+tensorflow" in self.spec:
            env.set("TENSORFLOW_DIR",
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib,
                        "python{0}/site-packages/tensorflow".format(
                        self.spec["python"].version.up_to(2))) + ";" +
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib64,
                        "python{0}/site-packages/tensorflow".format(
                        self.spec["python"].version.up_to(2)))
                    )
            env.set("TENSORFLOW_INC",
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib,
                        "python{0}/site-packages/tensorflow/include".format(
                        self.spec["python"].version.up_to(2))) + ";" +
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib64,
                        "python{0}/site-packages/tensorflow/include".format(
                        self.spec["python"].version.up_to(2)))
                    )

    @sanitize_paths
    def setup_run_environment(self, env):
        env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        env.prepend_path("FHICL_FILE_PATH", self.prefix.job)
        env.prepend_path("FW_SEARCH_PATH", self.prefix.config_data)

    def setup_run_environment(self, env):
        env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        env.prepend_path("FHICL_FILE_PATH", self.prefix.job)
        env.prepend_path("FW_SEARCH_PATH", self.prefix.config_data)
        env.set("TRITON_DIR", self.spec["triton"].prefix.lib)
        if "+tensorflow" in self.spec:
            env.set("TENSORFLOW_DIR",
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib,
                        "python{0}/site-packages/tensorflow".format(
                        self.spec["python"].version.up_to(2))) + ";" +
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib64,
                        "python{0}/site-packages/tensorflow".format(
                        self.spec["python"].version.up_to(2)))
                    )
            env.set("TENSORFLOW_INC",
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib,
                        "python{0}/site-packages/tensorflow/include".format(
                        self.spec["python"].version.up_to(2))) + ";" +
                    join_path(
                        self.spec["py-tensorflow"].prefix.lib64,
                        "python{0}/site-packages/tensorflow/include".format(
                        self.spec["python"].version.up_to(2)))
                    )

    def flag_handler(self, name, flags):
        if name == "cxxflags" and self.spec.compiler.name == "gcc":
            flags.append("-Wno-error=deprecated-declarations")
            flags.append("-Wno-error=class-memaccess")
            flags.append("-Wno-error=ignored-attributes")
        return (flags, None, None)
