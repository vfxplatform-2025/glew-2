#!/usr/bin/env bash
set -e

# 1) 버전 결정
version="${REZ_BUILD_PROJECT_VERSION:-$(basename "$(pwd)" | cut -d- -f2)}"
archive="glew-${version}.tgz"

# 2) SourceForge URL
url="https://downloads.sourceforge.net/project/glew/glew/${version}/${archive}"

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source_dir="${script_dir}/source"

# 3) 다운로드 및 압축 해제
mkdir -p "${source_dir}"
cd "${source_dir}"

if [ ! -f "${archive}" ]; then
    echo "⏳ Downloading GLEW ${version} source..."
    curl -L -o "${archive}" "${url}"
else
    echo "✅ ${archive} already exists."
fi

rm -rf "glew-${version}"
echo "📂 Extracting ${archive}"
tar -xzf "${archive}"

echo "✅ GLEW ${version} source ready: ${source_dir}/glew-${version}"

