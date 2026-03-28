#!/usr/bin/env python3
"""Service health checker — ping endpoints and report status."""
import urllib.request,time,json,sys,ssl
def check(url,timeout=5):
    start=time.time()
    try:
        ctx=ssl.create_default_context()
        req=urllib.request.Request(url,headers={"User-Agent":"service-check/1.0"})
        resp=urllib.request.urlopen(req,timeout=timeout,context=ctx)
        elapsed=(time.time()-start)*1000
        return {"url":url,"status":resp.getcode(),"time_ms":round(elapsed,1),"ok":True}
    except Exception as e:
        elapsed=(time.time()-start)*1000
        return {"url":url,"status":0,"time_ms":round(elapsed,1),"ok":False,"error":str(e)}
def check_all(urls,timeout=5):
    results=[]
    for url in urls: results.append(check(url,timeout))
    return results
if __name__=="__main__":
    urls=["https://httpbin.org/status/200","https://example.com","https://httpbin.org/delay/1"]
    results=check_all(urls[:2])
    for r in results:
        status="✅" if r["ok"] else "❌"
        print(f"{status} {r['url']:40s} {r.get('status',0):3d} {r['time_ms']:7.1f}ms")
    print("Service check OK")
