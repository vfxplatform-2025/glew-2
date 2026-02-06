# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True)

def clean_dir(path):
    if os.path.isdir(path):
        print(f"🧹 Cleaning directory: {path}")
        for item in os.listdir(path):
            if item.endswith(".rxt"):
                continue
            full = os.path.join(path, item)
            if os.path.isdir(full):
                shutil.rmtree(full)
            else:
                os.remove(full)

def ensure_source(version, script_dir):
    src = os.path.join(script_dir, "source", f"glew-{version}")
    if not os.path.isdir(src):
        print("📦 Source not found. Downloading…")
        run_cmd("bash get_source.sh", cwd=script_dir)
    else:
        print("✅ Source exists.")

def copy_package_py(script_dir, install_root):
    src = os.path.join(script_dir, "package.py")
    dst = os.path.join(install_root, "package.py")
    shutil.copy(src, dst)
    print(f"📄 package.py → {dst}")

def build(source_path, build_path, install_path_env, targets):
    name         = os.environ.get("REZ_BUILD_PROJECT_NAME", "glew")
    version      = os.environ["REZ_BUILD_PROJECT_VERSION"]
    script_dir   = source_path
    src_root     = os.path.join(script_dir, "source", f"{name}-{version}")
    install_root = f"/core/Linux/APPZ/packages/{name}/{version}"

    # 소스가 없으면 get_source.sh 호출
    ensure_source(version, script_dir)

    # build_path 정리
    clean_dir(build_path)
    if "install" in targets and os.path.isdir(install_root):
        clean_dir(install_root)

    # 빌드
    run_cmd(f"make -C {src_root} -j{os.cpu_count()}")

    # 설치
    if "install" in targets:
        run_cmd(
            f"make -C {src_root} install "
            f"GLEW_DEST={install_root} "
            f"INCLUDEDIR={install_root}/include "
            f"LIBDIR={install_root}/lib "
            f"BINDIR={install_root}/bin "
            f"SYSTEM=linux"
        )
        copy_package_py(script_dir, install_root)

    print(f"✅ GLEW-{version} build/install complete → {install_root}")

if __name__ == "__main__":
    build(
        source_path        = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path         = os.environ["REZ_BUILD_PATH"],
        install_path_env   = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets            = sys.argv[1:],
    )

