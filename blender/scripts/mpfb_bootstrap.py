"""Bootstrap MPFB2 extension in Blender 5.0 background mode (isolated user extensions dir).

Usage from a character build script:
    import sys
    sys.path.insert(0, r"D:\\AI_Studio\\AI\\blender\\scripts")
    import mpfb_bootstrap
    HumanService = mpfb_bootstrap.dynamic_import("mpfb.services.humanservice", "HumanService")

Launch Blender with:
    BLENDER_USER_EXTENSIONS="D:/AI_Studio/AI/third_party/mpfb_extensions" blender.exe ...
Does not modify the user's global Blender extensions/config.
"""
import bpy
import importlib
import sys


def ensure_mpfb_enabled():
    mods = [m for m in sys.modules if m.startswith("bl_ext.user_default.mpfb")]
    if not mods:
        bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb")
    return [m for m in sys.modules if m.startswith("bl_ext.user_default.mpfb")]


def dynamic_import(absolute_package_str, key):
    ensure_mpfb_enabled()
    candidates = [m for m in sys.modules if m.endswith(absolute_package_str)]
    candidates.append("bl_ext.user_default." + absolute_package_str)
    candidates.append(absolute_package_str)
    for name in candidates:
        try:
            m = importlib.import_module(name)
            if hasattr(m, key):
                return getattr(m, key)
        except Exception:
            continue
    raise ValueError("No loadable MPFB module for " + absolute_package_str)
