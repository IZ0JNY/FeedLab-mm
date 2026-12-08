#!/bin/bash
# mm-FeedLab Pro: installs the Palace FEM solver (https://github.com/awslabs/palace, Apache-2.0) inside the WSL2
# distribution used by mm-FeedLab. Run as root (wsl -u root), fed on stdin by feedlab/palace_wsl.py.
# Everything goes in /opt/feedlab-palace; the command /usr/local/bin/feedlab-palace runs Palace with its MPI.
# Lines starting with "@@STEP " tell the app which step is running.
set -eo pipefail
export DEBIAN_FRONTEND=noninteractive
PREFIX=/opt/feedlab-palace
SPACK_BRANCH="${SPACK_BRANCH:-releases/v1.2}"
JOBS="${JOBS:-$(nproc)}"

echo "@@STEP packages"
apt-get update -q
apt-get install -y -q build-essential gfortran git cmake pkg-config python3 file bzip2 ca-certificates gzip \
  lsb-release patch tar unzip xz-utils zstd curl

echo "@@STEP spack"
mkdir -p "$PREFIX"
if [ ! -d "$PREFIX/spack/.git" ]; then
  git clone -q --depth=2 --branch "$SPACK_BRANCH" https://github.com/spack/spack.git "$PREFIX/spack" \
    || git clone -q --depth=2 https://github.com/spack/spack.git "$PREFIX/spack"
fi
. "$PREFIX/spack/share/spack/setup-env.sh"
spack compiler find >/dev/null || true
spack external find --not-buildable cmake perl >/dev/null 2>&1 || true

echo "@@STEP palace"
# binaries from the Spack build cache when available, the rest is compiled here (30-90 minutes)
spack install -j "$JOBS" --use-buildcache auto palace

echo "@@STEP wrapper"
cat > /usr/local/bin/feedlab-palace <<'WRAP'
#!/bin/bash
# runs Palace (installed by mm-FeedLab Pro) with its own MPI: feedlab-palace -np 4 config.json
export OMPI_ALLOW_RUN_AS_ROOT=1 OMPI_ALLOW_RUN_AS_ROOT_CONFIRM=1
. /opt/feedlab-palace/spack/share/spack/setup-env.sh
spack load palace
exec palace "$@"
WRAP
chmod +x /usr/local/bin/feedlab-palace

echo "@@STEP test"
feedlab-palace --help >/dev/null
echo "@@DONE $(spack find --format '{version}' palace | head -1)"
