# SPDX-FileCopyrightText: 2026 Tom Berczeller
# SPDX-License-Identifier: GPL-3.0-or-later
"""Shared helpers for Blender operators and handlers."""

import os

import bpy


def preferences(context=None):
    return (context or bpy.context).preferences.addons[__package__].preferences


def path_key(path):
    return os.path.normcase(os.path.realpath(path))


def require_finished(result, action):
    if 'FINISHED' not in result:
        raise RuntimeError(f"{action} cancelled")


def set_handlers(bindings, enabled):
    for handlers, fn in bindings:
        if enabled and fn not in handlers:
            handlers.append(fn)
        elif not enabled and fn in handlers:
            handlers.remove(fn)


def modal_running(prefixes=("TRANSFORM_OT", "transform.")):
    """True while a transform (grab/rotate/scale drag) is running in any window."""
    wm = bpy.context.window_manager
    if wm is None:
        return False
    for win in wm.windows:
        try:
            ops = win.modal_operators
        except AttributeError:
            return False
        if any(op.bl_idname.startswith(prefixes) for op in ops):
            return True
    return False
