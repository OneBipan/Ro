import bpy, os, json, time
scn = bpy.context.scene; HERE = os.path.dirname(bpy.data.filepath)
E = json.load(open(HERE + "/events9.json"))
out = HERE + "/exr9/"; os.makedirs(out, exist_ok=True)
tasks = []
for f0, f1, nm in E["shots"]: tasks += [(f, nm) for f in range(f0, min(f1, 1176))]
only = os.environ.get("ONLY")
if only: tasks = [t for t in tasks if str(t[0]) in only.split(",")]
deadline = time.time() + float(os.environ.get("BUDGET", "1080"))
for f, cam in tasks:
    fn = out + f"s_{f:04d}.exr"
    if os.path.exists(fn) and os.path.getsize(fn) > 0: continue
    if time.time() > deadline: break
    scn.camera = bpy.data.objects[cam]; scn.frame_set(f); scn.render.filepath = fn
    t = time.time(); bpy.ops.render.render(write_still=True)
    print("FRAME", f, round(time.time() - t, 1), flush=True)
print("RENDER9 PASS DONE")
