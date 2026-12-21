# SPDX-FileCopyrightText: 2026 Tom Berczeller
# SPDX-License-Identifier: GPL-3.0-or-later
"""Run with blender -b --factory-startup --python-exit-code 1 -P tests/blender.py."""

import importlib.util
from pathlib import Path
from statistics import median
import sys
import tempfile
from time import perf_counter
from types import SimpleNamespace
from unittest.mock import patch

import bpy
from mathutils import Matrix, Vector
import numpy as np


def test_exports(folder, a, b):
    scene = ctx.scene
    scene.blaya_export_folder = str(folder)
    a.name, b.name = "Door:A", "Door?A"
    for obj in (a, b):
        export.add_root(scene, obj)
    try:
        bpy.ops.blaya.export_unity(mode='ALL')
    except RuntimeError as exc:
        assert "both export" in str(exc)
    else:
        raise AssertionError("Expected conflicting export paths")
    assert not list(folder.glob("*.fbx"))
    b.name = "Second"
    a.location.x = 4
    ctx.view_layer.update()
    mod = a.modifiers.new(addon.ops_mesh.PREVIEW_NAME, 'SUBSURF')
    with patch.object(export, 'bpy', wraps=bpy) as proxy:
        proxy.ops.export_scene.fbx.return_value = {'CANCELLED'}
        proxy.types = bpy.types
        path, _, error = export.export_root(ctx, a, True, False)
        assert not path and "cancelled" in error and export.PATH_KEY not in a
    assert mod.show_render and mod.show_viewport and a.location.x == 4
    assert bpy.ops.blaya.export_unity(mode='ALL') == {'FINISHED'}
    assert len(list(folder.glob("*.fbx"))) == 2
    assert mod.show_render and mod.show_viewport
    a.modifiers.remove(mod)
    a.location.x = 0
    ctx.view_layer.update()


def test_visibility(a, b):
    parent = bpy.data.objects.new("Group", None)
    ctx.collection.objects.link(parent)
    a.parent = b.parent = parent
    first = ctx.view_layer
    second = ctx.scene.view_layers.new("Other")
    first.update()
    second.update()
    a.hide_set(True, view_layer=first)
    sync = empty.sync_group_visibility
    sync(first)
    parent.hide_set(True, view_layer=first)
    sync(first)
    assert b.hide_get(view_layer=first)
    sync(second)
    assert not b.hide_get(view_layer=second)
    a.name = "Renamed"
    parent.hide_set(False, view_layer=first)
    sync(first)
    assert a.hide_get(view_layer=first) and not b.hide_get(view_layer=first)
    a.hide_set(False, view_layer=first)
    a.parent = b.parent = None
    first.update()


def test_cut(a, b):
    mesh = a.data
    record = {"created": [], "swaps": []}
    clip.clip_objects(ctx, [a], Vector(), Vector((1, 0, 0)), keep='BOTH', record=record)
    assert a.data != mesh and b.data == mesh and len(record["created"]) == 1
    clip.undo_record(record)
    assert a.data == b.data == mesh and len(mesh.vertices) == 8


def test_uv(a):
    bpy.ops.object.select_all(action='DESELECT')
    a.select_set(True)
    ctx.view_layer.objects.active = a
    bpy.ops.object.mode_set(mode='EDIT')
    try:
        bpy.ops.mesh.select_all(action='DESELECT')
        entry = uv.entry_for(a)
        assert entry["ok"]
        for kind in ("seg", "tri"):
            rows = uv._rows(entry, kind, {0})
            assert np.array_equal(rows, np.flatnonzero(entry[kind + "_island"] == 0))
        assert uv.select_island(ctx, (a.name, 0), 'REPLACE')
        assert uv.selection_snapshot(ctx)[a.name].sum() == len(entry["islands"][0])
    finally:
        bpy.ops.object.mode_set(mode='OBJECT')


def test_saves(folder):
    assert save.autosave_folder(ctx) == save.autosave_folder(ctx)
    for name in ("A", "B"):
        project = folder / name / "Chair.blend"
        project.parent.mkdir()
        bpy.ops.wm.save_as_mainfile(filepath=str(project))
        for _ in range(4):
            assert save.auto_save(ctx)
        current = Path(save.autosave_folder(ctx))
        assert len(list(current.glob("*.blend"))) == 3
        if name == "A":
            first = current
    assert current != first and len(list(first.glob("*.blend"))) == 3
    before = set(current.iterdir())
    with patch.object(save, 'bpy', wraps=bpy) as proxy:
        proxy.data = bpy.data
        proxy.path = bpy.path
        proxy.ops.wm.save_as_mainfile.return_value = {'CANCELLED'}
        assert not save.auto_save(ctx)
    assert save._autosave["error"] and set(current.iterdir()) == before


def test_reload(folder):
    layer = ctx.view_layer
    a, b = bpy.data.objects["Renamed"], bpy.data.objects["Second"]
    parent = bpy.data.objects["Group"]
    a.parent = b.parent = parent
    layer.update()
    empty.sync_group_visibility(layer)
    a.hide_set(True)
    parent.hide_set(True)
    layer.update()
    assert b.hide_get()
    path = str(folder / "Reload.blend")
    bpy.ops.wm.save_as_mainfile(filepath=path)
    bpy.ops.wm.open_mainfile(filepath=path)
    empty.sync_group_visibility(ctx.view_layer)
    bpy.data.objects["Group"].hide_set(False)
    ctx.view_layer.update()
    assert bpy.data.objects["Renamed"].hide_get()
    assert not bpy.data.objects["Second"].hide_get()


def test_timer():
    ctx.window_manager.blaya_auto_save = True
    try:
        event = SimpleNamespace(type='TIMER')
        assert save.BLAYA_OT_auto_save.modal(SimpleNamespace(), ctx, event) == {'PASS_THROUGH'}
    finally:
        ctx.window_manager.blaya_auto_save = False


def benchmark():
    region = SimpleNamespace(width=1920, height=1080)
    view = SimpleNamespace(perspective_matrix=Matrix.Identity(4))
    mesh = bpy.data.meshes.new("Benchmark")
    mesh.vertices.add(1000000)
    mesh.vertices.foreach_set("co", np.random.default_rng(42).random(3000000, dtype=np.float32))
    obj = bpy.data.objects.new("Benchmark", mesh)
    cache = clip.OutlineCache()
    cold, warm = [], []
    for i in range(10):
        view.perspective_matrix[0][3] = i * 0.01
        start = perf_counter()
        result = cache.get(region, view, [obj])
        cold.append((perf_counter() - start) * 1000)
        assert result and result is not getattr(cache, "previous", None)
        cache.previous = result
        start = perf_counter()
        assert cache.get(region, view, [obj]) is result
        warm.append((perf_counter() - start) * 1000)
    obj.matrix_world = Matrix.Translation((1, 0, 0))
    assert cache.get(region, view, [obj]) is not result
    print(f"Outline median in ms, rebuild {median(cold):.3f}, reuse {median(warm):.3f}")


if not bpy.app.background or "--factory-startup" not in sys.argv:
    raise RuntimeError("Use a separate background Blender with factory settings")

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("blaya_test", root / "__init__.py")
addon = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = addon
spec.loader.exec_module(addon)
ctx = bpy.context
clip, export, empty, save, uv = addon.ops_clip, addon.ops_export, addon.ops_empty, addon.ops_save, addon.ops_uvisland
with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    prefs = SimpleNamespace(unity_apply_scale='FBX_SCALE_ALL', unity_apply_transform=True,
                            unity_tangents=False, unity_triangulate=True, autosave_folder=tmp,
                            autosave_interval=30, autosave_limit=3, group_hide_children=True)
    addon.keymap_install.preset_path = lambda: str(folder / "Blaya.py")
    export._prefs = save._prefs = empty._prefs = lambda *args: prefs
    for _ in range(2):
        addon.register()
        addon.unregister()
        for handlers, fn in (*empty._handlers, *save._handlers, *uv._handlers):
            assert fn not in handlers
        assert clip._invalidate_geometry not in bpy.app.handlers.depsgraph_update_post
        assert not bpy.app.timers.is_registered(addon._refresh_keymap)
    addon.register()
    try:
        from blaya_test import keymap
        def shortcuts():
            return [(name, op, event) for name, _, content in keymap.build()
                    for op, event, _ in content.get("items", []) if op.startswith("blaya.")]
        bindings = shortcuts()
        assert bindings and bindings == shortcuts()
        cube = ctx.object
        other = cube.copy()
        ctx.collection.objects.link(other)
        test_exports(folder, cube, other)
        test_cut(cube, other)
        test_visibility(cube, other)
        test_uv(cube)
        test_saves(folder)
        test_reload(folder)
        test_timer()
        benchmark()
    finally:
        addon.unregister()
print("Blaya regression checks passed")
