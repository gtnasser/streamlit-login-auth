import sys
import tomllib
import pathlib

PROJECT_DIR = pathlib.Path(__file__).parent

def get_modules_info(all: bool = False) -> dict:
    modules = {}
    for name, module in sys.modules.items():
        if module is None or not hasattr(module, "__file__"):
            continue
        version = getattr(module, "__version__", "n/a")
        file = getattr(module, "__file__", "")
        try:
            path = pathlib.Path(str(module.__file__)).resolve()
            if (all or PROJECT_DIR in path.parents) and "venv" not in path.parts:
                version = getattr(module, "__version__", "n/a")
                if version:
                    modules[name] = version
        except Exception as e:
            print('ERR', 'utils.get_modules_info()', name, e)
            pass
    return modules


def get_release_info(section: str = '') -> dict:
    try:
        with open(pathlib.Path(__file__).parent / "release.toml", "rb") as f:
            data = tomllib.load(f)
        if section:
            return data.get(section, {})
        else:
            return data
    except Exception as e:
        print('ERR', 'utils.get_release_info()', e)
        return {}


