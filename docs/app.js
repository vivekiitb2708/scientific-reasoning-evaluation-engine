"use strict";
// ChemReason browser workbench: no external APIs, no real-model accuracy claims.
const $=id=>document.getElementById(id);
const DOMAINS={Physical:"Physical Chemistry",Analytical:"Analytical Chemistry",Organic:"Organic Chemistry",Inorganic:"Inorganic Chemistry","Methods & safety":"Methods & Safety"};
const RUBRIC=["Scientific accuracy","Logical reasoning","Calculation accuracy","Clarity","Completeness"];
const COLORS=["#218e8a","#469bc1","#d0a270","#94b3bb"];
let records=[],active=null,grades={};
function el(tag,cls,text){const x=document.createElement(tag);if(cls)x.className=cls;if(text!==undefined)x.textContent=String(text);return x}
function normalize(c){return Object.assign({},c,{type:typeof c.expected==="number"&&Number.isFinite(c.expected)?"numeric":"conceptual"})}
function verify(c,value,unit){
 if(c.type!=="numeric")return {status:"review",message:"Conceptual response requires independent human review."};
 if(typeof value!=="number"||!Number.isFinite(value))return {status:"fail",message:"Enter a finite numerical value."};
 if(unit.trim()!==c.unit)return {status:"fail",message:"Unit mismatch: exact expected label is "+c.unit};
 const tolerance=Math.max(.005*Math.max(Math.abs(value),Math.abs(c.expected)),.005);
 return Math.abs(value-c.expected)<=tolerance?{status:"pass",message:"Numeric match. Exact unit and value pass tolerance; the reasoning has not been checked."}:{status:"fail",message:"Numeric mismatch outside 0.5% relative or 0.005 absolute tolerance."}
}
function countBy(key,arr=records){return arr.reduce((m,x)=>(m[x[key]]=(m[x[key]]||0)+1,m),{})}
function chart(){
 $("metric-total").textContent=records.length;$("metric-domains").textContent=Object.keys(countBy("domain")).length;
 $("metric-numeric").textContent=records.filter(x=>x.type==="numeric").length;
 $("metric-reviewed").textContent=records.filter(x=>x.review_status&&!/pending/i.test(x.review_status)).length;
 const counts=countBy("domain"),maximum=Math.max(1,...Object.values(counts));
 $("domain-chart").replaceChildren();
 for(const [key,name] of Object.entries(DOMAINS)){const n=counts[key]||0,line=el("div","chart-line"),track=el("div","bar-track"),fill=el("div","bar-fill");
 fill.style.width=100*n/maximum+"%";track.append(fill);line.append(el("b","",name),track,el("strong","",n));$("domain-chart").append(line);}
 const data=Object.entries(countBy("error_type")).sort((a,b)=>b[1]-a[1]),buckets=data.slice(0,3);
 buckets.push(["Other error classes",data.slice(3).reduce((n,x)=>n+x[1],0)]);
 $("error-types").textContent=data.length;$("error-legend").replaceChildren();let start=0;const stops=[];
 buckets.forEach(([name,n],i)=>{const end=start+360*n/records.length;stops.push(COLORS[i]+" "+start+"deg "+end+"deg");start=end;
 const r=el("div","legend-row"),sw=el("span","swatch");sw.style.background=COLORS[i];r.append(sw,el("span","",name),el("b","",n));$("error-legend").append(r);});
 $("donut").style.background="conic-gradient("+stops.join(",")+")";
}
function visible(){const d=$("domain-filter").value,t=$("type-filter").value,q=$("search").value.toLowerCase().trim();
 return records.filter(c=>(d==="all"||c.domain===d)&&(t==="all"||c.type===t)&&(!q||[c.id,c.domain,c.question,c.error_type].some(s=>String(s).toLowerCase().includes(q))))}
function drawCases(){
 const list=$("cases"),data=visible();list.replaceChildren();
 $("result-count").textContent=data.length;$("library-summary").textContent=data.length+" of "+records.length+" cases";
 if(!data.length){list.append(el("p","empty-state","No matching cases. Try changing your search or filters."));return;}
 for(const c of data){const b=el("button","case-item");b.type="button";b.setAttribute("role","option");b.setAttribute("aria-selected",String(active&&active.id===c.id));
 const h=el("div","case-row-top");h.append(el("span","",c.id),el("span","",c.type==="numeric"?"∑ Numeric":"◇ Conceptual"));
 b.append(h,el("div","case-description",c.question),el("div","case-meta",DOMAINS[c.domain]||c.domain));b.addEventListener("click",()=>select(c.id));list.append(b);}
}
function reveal(open){$("reference-panel").hidden=!open;$("reveal").setAttribute("aria-expanded",String(open));$("reveal").textContent=open?"Hide reference & analysis ↑":"Reveal reference & analysis ↓";}
function select(id){const c=records.find(x=>x.id===id);if(!c)return;active=c;
 $("case-number").textContent=c.id;$("question-title").textContent=DOMAINS[c.domain]||c.domain;$("question-prompt").textContent=c.question;
 $("case-type").textContent=c.type==="numeric"?"∑ NUMERIC TASK":"◇ CONCEPTUAL TASK";$("candidate-response").textContent=c.candidate_response;
 $("reference-answer").textContent=c.reference_answer;$("error-name").textContent=c.error_type;$("feedback").textContent=c.feedback;
 $("review-label").textContent=c.review_status||"Pending human review";
 $("verify-panel").hidden=c.type!=="numeric";$("verify-value").value="";$("verify-unit").value=c.unit||"";
 $("verify-result").className="verify-result";$("verify-result").textContent="Enter a result to compare against the reference value.";
 reveal(false);rubric();drawCases();
}
function currentGrades(){return grades[active.id]||Object.fromEntries(RUBRIC.map(x=>[x,null]))}
function rubric(){const node=$("rubric-fields");node.replaceChildren();const g=currentGrades();
 for(const key of RUBRIC){const row=el("div","rubric-row"),buttons=el("div","rating-buttons");for(const val of [-1,0,1,2]){
 const v=val<0?null:val,b=el("button","",val<0?"N/A":val);b.type="button";b.setAttribute("aria-label",key+": "+(v===null?"not applicable":v+" out of 2"));
 b.setAttribute("aria-pressed",String(g[key]===v));b.addEventListener("click",()=>{grades[active.id]=Object.assign({},g,{[key]:v});rubric()});buttons.append(b)}
 row.append(el("label","",key),buttons);node.append(row);}
 const v=Object.values(g).filter(x=>x!==null);$("rubric-score").textContent=v.length?v.reduce((a,b)=>a+b,0)+" / "+2*v.length:"Not rated";
}
function exportReview(){if(!active)return;const g=currentGrades(),v=Object.values(g).filter(x=>x!==null),review={schema_version:"1.0",case_id:active.id,domain:active.domain,review_status:"draft human annotation",candidate_source:"constructed illustrative response",rubric:g,score:v.reduce((a,b)=>a+b,0),max_score:v.length*2,created_at:new Date().toISOString(),limitations:"Not expert validated and not a real model score."};
 const blob=new Blob([JSON.stringify(review,null,2)+"\n"],{type:"application/json"}),url=URL.createObjectURL(blob),link=el("a");
 link.href=url;link.download=active.id+"-draft-review.json";document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1500);
}
async function init(){
 $("domain-filter").addEventListener("change",drawCases);$("type-filter").addEventListener("change",drawCases);$("search").addEventListener("input",drawCases);
 $("random-case").addEventListener("click",()=>{const a=visible();if(a.length)select(a[Math.floor(Math.random()*a.length)].id)});
 $("reveal").addEventListener("click",()=>reveal($("reference-panel").hidden));$("download-review").addEventListener("click",exportReview);
 $("verify-form").addEventListener("submit",e=>{e.preventDefault();const val=$("verify-value").value.trim();const result=verify(active,val===""?NaN:Number(val),$("verify-unit").value);$("verify-result").className="verify-result "+result.status;$("verify-result").textContent=result.message;});
 try{const response=await fetch("./benchmark.json",{cache:"no-cache"});if(!response.ok)throw Error("HTTP "+response.status);const data=await response.json();if(!Array.isArray(data)||!data.length||data.some(x=>!x.id||!x.question||!x.domain))throw Error("Invalid dataset");
 records=data.map(normalize);for(const [key,value] of Object.entries(DOMAINS)){const o=el("option","",value);o.value=key;$("domain-filter").append(o)}
 chart();$("load-state").textContent=records.length+" draft cases ready";select(records[0].id);
 }catch(e){$("load-state").textContent="Dataset unavailable";$("cases").replaceChildren(el("p","empty-state","Unable to load benchmark.json: "+e.message+". Serve docs over HTTP."));$("question-title").textContent="Dataset unavailable";}
}
if(typeof document!=="undefined")document.addEventListener("DOMContentLoaded",init);
if(typeof module!=="undefined")module.exports={normalize,verify,countBy};
