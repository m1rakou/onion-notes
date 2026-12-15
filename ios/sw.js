// 念 offline cache. Network first for the page (a new version arrives as soon as the phone is online), cache when offline.
// Only app files are cached. Notes live in localStorage / IndexedDB and are never touched here.
const CACHE='nian-ios-2f98a3aaf1eb';
const FILES=['./','index.html','manifest.webmanifest','icons/apple-touch-icon.png','icons/icon-192.png','icons/icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('nian-ios-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
// Network first, but give up after 3 s and use the cache; a non-ok page (404/500) never replaces a cached copy.
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  e.respondWith((async()=>{
    const cache=await caches.open(CACHE),nav=r.mode==='navigate';
    const cached=async()=>(await cache.match(r,{ignoreSearch:true}))||(nav?await cache.match('index.html'):undefined);
    try{
      const res=await Promise.race([fetch(r,{cache:'no-cache'}),new Promise((_,no)=>setTimeout(()=>no(new Error('slow')),3000))]);
      if(res.ok){cache.put(r,res.clone());return res}
      return (await cached())||res;
    }catch(err){return (await cached())||Response.error()}
  })())});
