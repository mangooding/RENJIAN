"use strict";
(() => {
 const $=id=>document.getElementById(id), $$=selector=>[...document.querySelectorAll(selector)];
 const reader=$("reader"), zoom=$("zoom"), search=$("find"), shelf=$("shelf");
 const groups=["全部","春耕","夏耘","秋收","冬藏"];
 const pad=n=>String(n).padStart(2,"0");
 const stamp=s=>pad(Math.floor(s/60))+":"+pad(Math.floor(s%60))+(s%1?".5":"");
 const group=r=>groups[1+Math.floor((r.n-1)/6)];
 const caption=r=>r.term+" · "+r.name;
 const file=(r,plate=false)=>plate?"plates/"+r.id+".png":"cards/"+r.id+".jpg";
 const local=location.protocol==="file:";
 const catalogueTitle=document.title;
 let season=0, at=-1, plain=false;
 const row=idx=>residents[(idx+residents.length)%residents.length];
 const tabs=groups.map((g,i)=>{
   const button=document.createElement("button");
   button.textContent=g;button.onclick=()=>{season=i;filter()};
   $("seasons").append(button);
   return button;
 });
 const covers=residents.map((r,i)=>{
   const tile=document.createElement("a");
   tile.href="#"+r.id;tile.className="cover";tile.setAttribute("aria-label",caption(r));
   const cover=local?file(r):"thumbs/"+r.id+".jpg";
   tile.innerHTML='<img width="1024" height="1536" alt="" loading="lazy" decoding="async" src="'+cover+'"><span><small>'+r.term+'</small><b>'+r.name+'</b></span>';
   shelf.append(tile);
   const dot=document.createElement("button");
   dot.title=caption(r);dot.setAttribute("aria-label",dot.title);
   dot.onclick=()=>select(i);
   $("dial").append(dot);
   return tile;
 });
 function filter(){
   let n=0;
   const q=search.value.trim().toLowerCase().split(/\s+/);
   tabs.forEach((b,i)=>b.setAttribute("aria-pressed",String(season===i)));
   residents.forEach((r,i)=>{
     const s=[r.id,r.term,r.name,r.relic,r.office,r.aliases,group(r),cut[r.n].scene].join(" ");
     covers[i].hidden=!!(season&&groups[season]!==group(r))||!q.every(k=>s.includes(k));
     if(!covers[i].hidden)n++;
   });
   $("none").hidden=n>0;
   $("count").textContent=pad(n)+" / 24";
 }
 function paint(){
   const r=row(at), url=file(r,plain);
   $("pic").src=url;
   $("pic").alt=caption(r)+"。"+r.alt;
   if(zoom.open){$("big").src=url;$("big").alt=$("pic").alt}
   for(const id of ["save","full"]){
     const a=$(id),kind=plain?"原画":"卡图";
     a.href=url;
     if(local){
       a.textContent="打开"+kind+" ↗";
       a.title="打开大图后，可右键或长按保存";
     }else{
       a.download="人间-"+r.id+"-"+r.term+"-"+r.name+(plain?".png":".jpg");
       a.textContent="保存"+kind;
     }
   }
   for(const id of ["swap","change"]){
     $(id).textContent=plain?"看神卡正面":"看无字原画";
     $(id).setAttribute("aria-pressed",String(plain));
   }
 }
 function select(idx,write=true){
   const r=row(idx);
   if(write&&location.hash!=="#"+r.id)location.replace("#"+r.id);
   at=r.n-1;
   document.title=caption(r)+" · 人间守岁录";
   const scene=cut[r.n];
   $("pos").textContent=r.id+"  /  24";
   $("time").textContent=group(r)+"　·　"+r.term;
   $("god").textContent=r.name;
   $("duty").textContent=r.office;
   $("line").textContent=r.quote;
   $("story").textContent=r.story;
   $("relic").textContent=r.relic;
   $("icon").innerHTML=termMark(r.n);
   $("scene").textContent=scene.scene+"　"+stamp(scene.start);
   $("jump").href="../index.html#shot="+r.shot;
   $("jump").title="第 "+r.shot+" 镜　"+scene.scene;
   $("before").textContent=caption(row(at-1));
   $("after").textContent=caption(row(at+1));
   [...$("dial").children].forEach((b,i)=>i===at?b.setAttribute("aria-current","true"):b.removeAttribute("aria-current"));
   paint();
   if(!reader.open)reader.showModal();
   reader.scrollTop=0;
 }
 function route(){
   const id=location.hash.slice(1);
   const target=residents.find(r=>r.id===id||String(r.n)===id);
   if(target&&(!reader.open||at!==target.n-1))select(target.n-1,false);
   if(!target&&reader.open){zoom.close();reader.close()}
 }
 function close(){
   if(reader.open)reader.close();
   plain=false;
   at=-1;
   document.title=catalogueTitle;
   if(location.hash)location.replace("#");
 }
 function flip(){plain=!plain;paint()}
 function step(delta){select(at+delta)}
 $("reset").onclick=()=>{season=0;search.value="";filter();search.focus()};
 search.oninput=filter;
 search.onkeydown=e=>{
   if(e.key==="Enter")covers.find(b=>!b.hidden)?.click();
 };
 $("mount").onclick=()=>{zoom.showModal();paint()};
 $("swap").onclick=$("change").onclick=flip;
 $("collapse").onclick=()=>zoom.close();
 $("dismiss").onclick=$("close").onclick=close;
 reader.onclose=()=>{if(!reader.open)close()};
 $$("[data-step]").forEach(b=>b.onclick=()=>step(Number(b.dataset.step)));
 window.addEventListener("hashchange",route);
 window.addEventListener("pageshow",route);
 document.addEventListener("keydown",e=>{
   if(!reader.open||e.ctrlKey||e.metaKey||e.altKey||e.shiftKey||e.defaultPrevented)return;
   if(e.key==="ArrowLeft"||e.key==="ArrowRight"){e.preventDefault();step(e.key==="ArrowLeft"?-1:1)}
 });
 for(const d of [reader,zoom]){
   d.onclick=e=>{
     const b=d.getBoundingClientRect();
     if(e.target===d&&(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom))d.close();
   };
 }
 for(const area of [$("mount"),$("big")]){
   let source=null,swiped=false;
   area.addEventListener("touchstart",e=>{source=e.touches.length===1?e.touches[0]:null;swiped=false},{passive:true});
   area.addEventListener("touchend",e=>{
     if(!source||e.touches.length)return;
     const d=e.changedTouches[0],dx=d.clientX-source.clientX;
     if(Math.abs(dx)>48&&Math.abs(dx)>Math.abs(d.clientY-source.clientY)*1.5){swiped=true;step(dx<0?1:-1)}
   },{passive:true});
   area.addEventListener("click",e=>{if(swiped){e.preventDefault();e.stopImmediatePropagation();swiped=false}},true);
 }
 filter();route();
})();
