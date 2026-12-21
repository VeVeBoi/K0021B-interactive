/* Pyodide kör i en separat worker så att gränssnittet förblir tillgängligt. */
let py = null;
const BASE = "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/";
self.onmessage = async ({data}) => {
  try {
    if(data.type === "init"){
      self.postMessage({type:"status",text:"Hämtar Pythonmotorn …"});
      importScripts(BASE+"pyodide.js");
      py = await loadPyodide({indexURL:BASE});
      self.postMessage({type:"status",text:"Laddar NumPy, Pandas och Matplotlib …"});
      await py.loadPackage(["numpy","pandas","matplotlib"]);
      py.FS.mkdirTree("/home/pyodide/data");
      for(const [name,value] of Object.entries(data.files)){
        if(!/^[a-zA-Z0-9_]+\.csv$/.test(name)) continue;
        py.FS.writeFile("/home/pyodide/data/"+name,value);
      }
      await py.runPythonAsync(`
import os, io, contextlib, traceback, json, base64
os.chdir("/home/pyodide")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def _f3_run(source):
    plt.close("all")
    # Samma arbetsflöde som ett vanligt skript. Figurer fångas efter körningen.
    plt.show = lambda *args, **kwargs: None
    stdout = io.StringIO()
    result = {"stdout": "", "error": "", "figures": []}
    scope = {"__name__": "__main__"}
    try:
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stdout):
            exec(compile(source, "<övning>", "exec"), scope, scope)
    except BaseException:
        result["error"] = traceback.format_exc()
    result["stdout"] = stdout.getvalue()[:16000]
    for num in plt.get_fignums()[:8]:
        buf = io.BytesIO()
        try:
            plt.figure(num).savefig(buf, format="png", dpi=105, bbox_inches="tight")
            result["figures"].append(base64.b64encode(buf.getvalue()).decode("ascii"))
        except BaseException:
            result["error"] += traceback.format_exc()
    plt.close("all")
    return json.dumps(result)
`);
      self.postMessage({type:"ready"});
    } else if(data.type==="run" && py){
      py.globals.set("_f3_source",data.code);
      const raw=await py.runPythonAsync("_f3_run(_f3_source)");
      self.postMessage({type:"result",result:JSON.parse(raw)});
      py.globals.delete("_f3_source");
    }
  } catch(e){self.postMessage({type:"fatal",text:String(e)});}
};
