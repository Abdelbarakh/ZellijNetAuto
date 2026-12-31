from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from pathlib import Path
from functools import partial
import os,json
root=Path(__file__).resolve().parents[1]
s=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=root/"web"));Thread(target=s.serve_forever,daemon=True).start()
expected={"ZellijNet":"Route available","ZellijNOC":"Measurements analyzed","ZellijPacket":"Capture analyzed","ZellijNetAuto":"Drift detected","ZellijMesh":"Policy evaluated"}[root.name]
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"),args=["--no-sandbox"])
  for w,mode in [(1440,"light"),(1440,"dark"),(390,"light"),(320,"dark")]:
   page=b.new_page(viewport={"width":w,"height":920},color_scheme=mode)
   errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
   page.goto(f"http://127.0.0.1:{s.server_port}/")
   page.locator("#status").wait_for()
   assert page.locator("#status").inner_text()==expected
   if w==1440 and mode=="light" and os.getenv("CAPTURE"): page.screenshot(path=root/"assets/preview.png",full_page=True)
   if root.name=="ZellijNet":
    page.locator("#scenario").click();assert "Core-B" in page.locator("#detail").inner_text()
   if root.name=="ZellijPacket":
    page.locator("#file").set_input_files(root/"fixtures/sample.pcap");page.wait_for_function("document.querySelector('#origin').textContent==='Imported local file'");assert page.locator("#status").inner_text()==expected
    page.locator("#file").set_input_files({"name":"bad.pcap","mimeType":"application/octet-stream","buffer":b"bad"});page.wait_for_function("document.querySelector('#status').textContent==='Invalid input'")
   else:
    page.locator("#input").fill("{");page.locator("#run").click();assert page.locator("#status").inner_text()=="Invalid input"
    page.locator("#file").set_input_files(root/"fixtures/sample.json");page.wait_for_function("document.querySelector('#status').textContent!=='Invalid input'");assert page.locator("#status").inner_text()==expected
   page.locator("#reset").click();assert page.locator("#status").inner_text()==expected
   for l in ["en","de","fr","ar","es","pt-BR","zh-CN","ja","ko","hi","tr"]:
    page.locator("#language").select_option(l);assert page.locator("html").get_attribute("lang")==l
    assert page.locator("html").get_attribute("dir")==("rtl" if l=="ar" else "ltr")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+2"),(root.name,l,w)
   page.locator("#theme").click();assert not errors,errors
   page.close()
  b.close()
finally:s.shutdown();s.server_close()
print(root.name,"4 layouts × 11 locales, import, reset, invalid data and theme verified")
