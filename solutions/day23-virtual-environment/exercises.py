import json
import subprocess
import sys
import sysconfig
import tempfile
import venv
from pathlib import Path


# a venv is nothing but a second sys.prefix: same base, different home
def in_venv():
    return sys.prefix != sys.base_prefix


def run(cmd, **kwargs):
    result = subprocess.run(cmd, capture_output=True, text=True, **kwargs)
    if result.returncode != 0:
        raise RuntimeError(f"{cmd}\n{result.stderr}")
    return result


def interpreter_info(python):
    # ask any python.exe about itself: prefix, base prefix, site-packages
    probe = (
        "import json, sys, sysconfig; "
        "print(json.dumps({'version': sys.version.split()[0], "
        "'sys.prefix': sys.prefix, "
        "'sys.base_prefix': sys.base_prefix, "
        "'site_packages': sysconfig.get_paths()['purelib']}))"
    )
    return json.loads(run([python, "-c", probe]).stdout)


def pip_freeze(python):
    result = run([python, "-m", "pip", "freeze", "--quiet"])
    return sorted(line for line in result.stdout.splitlines() if line.strip())


def main():
    me = interpreter_info(sys.executable)
    print("=" * 62)
    print("Interpreter running this script")
    print("=" * 62)
    print(f"  python       : {sys.executable}")
    print(f"  version      : {me['version']}")
    print(f"  sys.prefix   : {me['sys.prefix']}")
    print(f"  base prefix  : {me['sys.base_prefix']}")
    print(f"  inside venv? : {in_venv()}")
    print()

    with tempfile.TemporaryDirectory(prefix="day23_") as tmp:
        sandbox = Path(tmp) / "sandbox_venv"
        print("=" * 62)
        print("Creating throwaway venv  (~ virtualenv venv)")
        print("=" * 62)
        venv.create(sandbox, with_pip=True)
        venv_py = str(
            sandbox / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python3")
        )
        print(f"  venv created at  : {sandbox}")
        print(f"  venv interpreter : {venv_py}")
        sandbox_info = interpreter_info(venv_py)
        print(f"  venv sys.prefix  : {sandbox_info['sys.prefix']}")
        print(f"  venv site-pack.  : {sandbox_info['site_packages']}")
        print()

        print("=" * 62)
        print("pip freeze right after creating  (expect empty)")
        print("=" * 62)
        freeze = pip_freeze(venv_py)
        print(f"  {freeze if freeze else '(no output)'}")
        print()

        print("=" * 62)
        print("pip install flask, then freeze  (dependency tree)")
        print("=" * 62)
        run([venv_py, "-m", "pip", "install", "--quiet", "--disable-pip-version-check", "flask"])
        after = pip_freeze(venv_py)
        for line in after:
            print(f"  {line}")
        installed = {line.split("==")[0] for line in after}
        print(
            f"  -> installed {len(installed)} top-level pins for 1 dep: "
            f"{sorted(installed - {'Flask'})}"
        )
        print()

        print("=" * 62)
        print("Isolation proof: global packages the venv CANNOT see")
        print("=" * 62)
        global_pkgs = pip_freeze(sys.executable)
        hidden = [p for p in global_pkgs if p.split("==")[0] not in installed]
        print(f"  global freeze knows {len(global_pkgs)} packages")
        if hidden:
            for line in hidden[:10]:
                print(f"    {line}")
            if len(hidden) > 10:
                print(f"    ... and {len(hidden) - 10} more hidden from the venv")
        else:
            print("  (global env is empty too — nothing to hide)")
        print()

        print("=" * 62)
        print("Two interpreters, side by side")
        print("=" * 62)
        for label, info in (("global", me), ("venv", sandbox_info)):
            print(f"  {label:<6} {info['version']:<8} {info['site_packages']}")
        print()

    print("temp dir (and venv) cleaned up on exit:", end=" ")
    print("venv gone" if not sandbox.exists() else "still there?!")


if __name__ == "__main__":
    main()
