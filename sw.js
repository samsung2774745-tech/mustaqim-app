const C="h100-v32",F=["./","index.html","manifest.webmanifest","icon.svg","icon-192.png","icon-512.png","pdf.min.mjs","pdf.worker.min.mjs"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{const q=e.request;if(q.method!=="GET"||new URL(q.url).origin!==location.origin)return;if(/\.pdf$/i.test(new URL(q.url).pathname))return;
const nc=!/\.pdf$/i.test(new URL(q.url).pathname);
e.respondWith((nc?fetch(q.url,{cache:"no-cache",credentials:"same-origin"}):fetch(q)).then(r=>{if(r.ok&&r.status===200){const x=r.clone();caches.open(C).then(c=>c.put(q,x))}return r}).catch(()=>caches.match(q).then(r=>r||(q.mode==="navigate"?caches.match("index.html"):Response.error()))))});
