"""Verify actual graphical Workbench receipts; never generate synthetic observations."""
import argparse, hashlib, json, struct
from pathlib import Path
from make import CASES, plane

TICKS=(0,32,128,256,512,1024)
CAPTURE=(0,128,512,1024)
SOURCE="8d24de345fb70859bb09fbfa2bc53853f54634f4"
NATIVE="4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496"
def sha(b): return hashlib.sha256(b).hexdigest()
def require(ok,msg):
    if not ok: raise AssertionError(msg)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("planes",type=Path)
    p.add_argument("visual",type=Path)
    p.add_argument("--thin",type=Path,required=True)
    p.add_argument("--native-lib",type=Path,required=True)
    p.add_argument("--receipt",type=Path,required=True)
    args=p.parse_args()
    log=(args.visual/"native-render.log").read_text(encoding="utf-8",errors="replace")
    require("OpenGL API 3.3.0 NVIDIA" in log and "NVIDIA GeForce GTX 1650 SUPER" in log,"wrong/missing native renderer")
    require("PLASTER_GRAPH_FAIL" not in log and "SCRIPT ERROR" not in log,"native script failure")
    require(sha(args.native_lib.read_bytes())==NATIVE,"native driver pin mismatch")
    def suite(planes,visual,cases,ticks,capture,thickness):
        observed={}
        captures=[]
        for c in cases:
            d=planes/c
            raw=(d/"plane.v2").read_bytes()
            require(raw==plane(c,thickness),c+" exact source plane differs")
            r=json.loads((visual/(c+"-receipt.json")).read_text(encoding="utf-8"))
            require(r["case"]==c and r["authored_sha256"]==sha(raw),c+" receipt identity mismatch")
            authored=bytearray()
            for i in range(0,len(raw),3): authored.extend(struct.pack("<I",raw[i]|raw[i+1]<<8))
            require(r["initial_and_reset_material_sha256"]==sha(authored),c+" exact named reset mismatch")
            rows=r["rows"]
            require(tuple(x["tick"] for x in rows)==ticks,c+" exact tick chronology mismatch")
            require(rows[0]["material_sha256"]==sha(authored),c+" initial ID hash")
            require(rows[0]["gypsum_cells"]==(70*thickness if c.endswith("board") else 0),c+" initial target")
            require(rows[0]["water_cells"]==(0 if c=="dry_board" else 1360),c+" initial Water")
            require(rows[0]["paste_cells"]==rows[0]["catch_paste_cells"]==rows[0]["catch_water_cells"]==0,c+" initial product")
            require(rows[0]["shelf_wall_cells"]==(70*thickness if c=="wet_wall" else 0),c+" initial inert shelf")
            for t in capture:
                f=visual/("%s-t%04d.png"%(c,t)); b=f.read_bytes()
                require(b[:8]==b"\x89PNG\r\n\x1a\n",str(f)+" invalid PNG")
                dims=struct.unpack(">II",b[16:24])
                require(dims==(1440,900),str(f)+" wrong framebuffer size")
                captures.append({"case":c,"tick":t,"size":dims,"sha256":sha(b)})
            observed[c]=r
        return observed,captures
    thick,thick_frames=suite(args.planes,args.visual,CASES,TICKS,CAPTURE,3)
    thin_log=(args.thin/"visual-all"/"native-render.log").read_text(encoding="utf-8",errors="replace")
    require("OpenGL API 3.3.0 NVIDIA" in thin_log and "NVIDIA GeForce GTX 1650 SUPER" in thin_log,"thin renderer missing")
    require("PLASTER_GRAPH_FAIL" not in thin_log and "SCRIPT ERROR" not in thin_log,"thin native script failure")
    thin,thin_frames=suite(args.thin/"planes",args.thin/"visual-all",("wet_board","dry_board"),(0,32,128,256,512),(0,128,512),1)
    rows={c:r["rows"] for c,r in thick.items()}
    wet,dry,wall,open_=([r for r in rows[c]] for c in CASES)
    require(wet[-1]["gypsum_cells"]==140 and wet[-1]["paste_cells"]==70,"thick surface conversion changed")
    require(all(r["catch_paste_cells"]==0 for r in wet),"thick shielding failed")
    require(all(r["gypsum_cells"]==210 for r in dry),"dry target unexpectedly converted")
    require(all(r["shelf_wall_cells"]==210 for r in wall),"inert shelf unexpectedly changed")
    require(all(r["paste_cells"]==0 for c in CASES[1:] for r in rows[c]),"control contains Paste")
    require(all(r["catch_water_cells"]==0 for r in wall),"water bypassed inert shelf")
    require(any(r["catch_water_cells"]>0 for r in open_[1:]),"open chute does not prove catch reach")
    thin_wet=thin["wet_board"]["rows"]
    thin_dry=thin["dry_board"]["rows"]
    require(all(r["gypsum_cells"]==70 for r in thin_dry),"dry thin membrane changed")
    require(all(r["paste_cells"]==0 for r in thin_dry),"dry thin product")
    require(thin_wet[-1]["gypsum_cells"]<70,"wet thin membrane stayed unchanged")
    require(any(r["catch_paste_cells"]>0 for r in thin_wet[1:]),"thin product did not reach catch")
    frames=thick_frames+thin_frames
    result={"status":"native graphical conversion, thickness-specific shielding and carry verified","source":SOURCE,"native_sha256":NATIVE,"renderer":"NVIDIA GeForce GTX 1650 SUPER OpenGL 3.3 Compatibility","thick_cases":thick,"thin_cases":thin,"thick_frames":thick_frames,"thin_frames":thin_frames,"scope":"fictional game fixture, no actual chemistry; no full clearance or fluid-mass claim"}
    args.receipt.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("PASS",6,"cases",34,"native samples",len(frames),"frames")
if __name__=="__main__": main()

