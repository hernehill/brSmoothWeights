"""Install for REZ"""

# Standard
import os
import sys

print("Appending rez_build_api.py to sys.path")
sys.path.append("/mnt/tools/rez_pipe/hh_rez_pckSetup")
import rez_build_api


# -----------------------------------------------
# The lists below will be 'copied' or 'symlinked' to destination.
# If building locally, user has the option to build with symlink.
# If releasing, symlink is not allowed.
DIRECTORY_LIST = ["modules"]  # destination will preserve full sub-paths
LEAF_DIRS = []  # only the leaf subdir will be copied/symlinked
FILE_LIST = []


if __name__ == "__main__":

    rez_build_api.build(
        DIRECTORY_LIST,
        FILE_LIST,
        create_version_symlinks=True,
        has_otls=False,
        leafs=LEAF_DIRS
    )

    # ----------------------------------
    # Modify and install module.mod
    source_dir = os.environ["REZ_BUILD_SOURCE_PATH"]
    dest_dir = os.environ["REZ_BUILD_INSTALL_PATH"]

    module_src = os.path.join(source_dir, "resources/module_template.mod")
    module_dest = os.path.join(dest_dir, "module.mod")
    module_location = os.path.join(dest_dir, "modules/brSmoothWeights")

    with open(module_src, 'r') as src:
        content = src.read()

    with open(module_dest, 'w') as dst:
        content = content.replace("MODULE_NAME", "brSmoothWeights")
        content = content.replace("PATH_TO_MODULE_CONTENT", module_location)
        dst.write(content)
