name = 'brSmoothWeights'

version = '1.2.1.hh.1.0.0'

authors = [
    'brSmoothWeights',
]

description = '''Rigging plugin'''

with scope('config') as c:
    import os
    c.release_packages_path = os.environ['HH_REZ_REPO_RELEASE_EXT']
    c.plugins.release_hook.hh_emailer.recipients = []

requires = [
    "maya",
]

private_build_requires = [
]

variants = [
]

def commands():
    env.REZ_BRSMOOTHWEIGHTS_ROOT = '{root}'
    env.MAYA_MODULE_PATH.append("{root}")


build_command = "rez python {root}/rez_build.py"
uuid = 'repository.brSmoothWeights'
