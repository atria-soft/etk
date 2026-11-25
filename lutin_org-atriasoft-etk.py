#!/usr/bin/python
import os

import lutin.image as image
import lutin.multiprocess as lutinMultiprocess
import lutin.tools as tools
import realog.debug as debug


def get_type():
    return "LIBRARY_DYNAMIC"


def get_desc():
    return "Ewol Tool Kit"


def get_licence():
    return "MPL-2"


def get_compagny_type():
    return "org"


def get_compagny_name():
    return "atria-soft"


# def get_maintainer():
# return "authors.txt"

# def get_version():
# return "version.txt"


def configure(target, my_module):
    my_module.add_src_file(
        [
            "src/main/org/atriasoft/etk/BorderRadius.java",
            "src/main/org/atriasoft/etk/Color.java",
            "src/main/org/atriasoft/etk/ConfigFont.java",
            "src/main/org/atriasoft/etk/Configs.java",
            "src/main/org/atriasoft/etk/Dimension1f.java",
            "src/main/org/atriasoft/etk/Dimension2f.java",
            "src/main/org/atriasoft/etk/Dimension3f.java",
            "src/main/org/atriasoft/etk/DimensionBorderRadius.java",
            "src/main/org/atriasoft/etk/DimensionInsets.java",
            "src/main/org/atriasoft/etk/Distance.java",
            "src/main/org/atriasoft/etk/Insets.java",
            "src/main/org/atriasoft/etk/NativeLoader.java",
            "src/main/org/atriasoft/etk/Platform.java",
            "src/main/org/atriasoft/etk/ThreadAbstract.java",
            "src/main/org/atriasoft/etk/Tools.java",
            "src/main/org/atriasoft/etk/Uri.java",
            "src/main/org/atriasoft/etk/math/Constant.java",
            "src/main/org/atriasoft/etk/math/FMath.java",
            "src/main/org/atriasoft/etk/math/Matrix2x3f.java",
            "src/main/org/atriasoft/etk/math/Matrix3f.java",
            "src/main/org/atriasoft/etk/math/Matrix4f.java",
            "src/main/org/atriasoft/etk/math/Quaternion.java",
            "src/main/org/atriasoft/etk/math/Transform3D.java",
            "src/main/org/atriasoft/etk/math/Vector2b.java",
            "src/main/org/atriasoft/etk/math/Vector2f.java",
            "src/main/org/atriasoft/etk/math/Vector2i.java",
            "src/main/org/atriasoft/etk/math/Vector3b.java",
            "src/main/org/atriasoft/etk/math/Vector3f.java",
            "src/main/org/atriasoft/etk/math/Vector3i.java",
            "src/main/org/atriasoft/etk/math/Vector4f.java",
            "src/main/org/atriasoft/etk/theme/Theme.java",
            "src/main/org/atriasoft/etk/util/ArraysTools.java",
            "src/main/org/atriasoft/etk/util/AutoUnLock.java",
            "src/main/org/atriasoft/etk/util/Dynamic.java",
            "src/main/org/atriasoft/etk/util/FilePos.java",
            "src/main/org/atriasoft/etk/util/Pair.java",
        ]
    )
    my_module.add_path("src/main/", type="java")

    my_module.add_external_depend("maven", "org.slf4j:slf4j-api", "2.1.0-alpha1")
    my_module.add_external_depend(
        "maven", "com.github.spotbugs:spotbugs-annotations", "4.9.8"
    )
    return True
