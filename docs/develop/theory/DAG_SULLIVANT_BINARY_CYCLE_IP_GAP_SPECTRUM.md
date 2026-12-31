# Exact upper integer-programming gap spectrum for binary pairwise K4-minor-free models and cactus lower endpoints
Complete written proof and independent exact finite replay. No Lean formalization claimed. Primary Sullivant (2006), https://www.jstage.jst.go.jp/article/tmj/58/3/58_3_433/_pdf/-char/en §5 final paragraph p444 explicitly asks impact of graph-minor structure on IP gap and singles out cycles. Theorem 3.6 gives cut-polytope system. Sullivant (2009), https://arxiv.org/pdf/0906.1784 Theorem 1.2 gives normality iff K4 minor-free. Targeted priority/forward-citation searches found no exact spectrum formula; bounded not absolute. The lower formula is a sharp union-bound companion, not a second independently identified public conjecture; Hunter–Worsley tree-type bounds credited, e.g. https://optimization-online.org/wp-content/uploads/2022/04/PairwiseIndependence_V4-2.pdf p13. Library-first: actual protected dev CategoricalCliqueSequentialInterval.lean blob ffae5e3d897ac87f5c49169e0ebe97dc55ed1359 models maximal-clique running intersection, not pairwise cycle model or IP gap. Repository PR search found no equivalent result.

## Upper gap
For nonempty finite simple K4-minor-free G, binary pairwise model (all singleton margins, even isolated; each edge observed, not full maximal cliques in triangles), target cell zero after relabeling, total N, vertex ones a_v, edge 00 b_e and disagreement d_e. For induced cycles C and odd F⊆E(C) of size ≥3:
U=min(N, all b_e, isolated N-a_v, all [N-(Σ_F d_e−Σ_{C\F} d_e)/(|F|−1)]).
This is the exact real maximum. Subtract t target-zero mass; total becomes N-t while singleton and disagreement counts are unchanged. Cut coordinates of apex-augmented G invertibly encode these margins. Since G+apex has no K5 minor, cut polytope is exactly edge bounds and chordless-cycle inequalities. Apex cycles are triangles, giving edge count nonnegativity; base odd F of size 1 independent of t and already feasible. Integer residual at t=floor U lies in the cone and column lattice (integer baseline witness minus t zero columns); normality gives nonnegative integer witness. Thus integer maximum floor U, including N=0 trivially.
Parity Σ_C d_e even, so numerator difference even. Let k=max(1, max induced C floor((|C|-1)/2)). Exact possible U−floor U values are rational fractions r/q, 0≤r<q≤k, worst 1−1/k. Sharp construction on C_(2q+1): N=3, vertex ones1, each edge table (00,01,10,11)=(1,1,1,0). Integer 3-coloring witness; independent support with total vertex ones 2q+1 forces nonzero mass≥(2q+1)/q, rotations of a maximal independent set each mass 1/q attain; real empty mass (q−1)/q. Lift to any longer induced cycle by equal-bit consecutive blocks (zero offdiagonals), outside deterministic zero (their singleton margins); no chords inside. Scale integer margins m=1,...,q for all residues r/q. q=1 gap0. This resolves cycle case and all K4-minor-free upper-gap spectra. No lower result outside stated cactus below, no prefix-order claims, no nonbinary claim.

## Cactus lower
For cactus G with r_e=edge 11 and a_v=vertex 1, real and integer minimum:
L=max(0,N−Σ_v a_v+Σ_e r_e−Σ_C min_{e∈C} r_e).
Moreover every integer value from L to floor U occurs. For a single cycle, set B=Σa−Σr (#weighted runs of proper nonempty support rows), R=min r. Proper nonempty mass≤B, full mass≤R, so zero mass≥N−B−R. Start from any integer witness whose zero count>L. If any proper support has ≥2 cyclic runs, split a run into an empty row, preserving margins and lowering zero count one. Otherwise every proper nonempty row is one interval; with full count f we have B=#proper rows and f<R. Proper intervals therefore cover all cycle edges internally. Select an inclusion-minimal submultiset of interval paths covering every edge. Each selected path has a private edge, and at least two paths are selected because no proper interval can span all edges. Subtract one directed full circulation from their aggregated edge flows, leaving starts/ends unchanged and at least two zero-flow edges (distinct private edges). Cut at one zero edge; decompose remaining integer flow in a directed line using starts/ends (singleton paths allowed). Another internal zero edge guarantees every residual path is proper (this removes need for any full-span path tail-swap). The same number of proper paths remains, with vertex counts reduced by one at each vertex, so adding a full row restores both margins. This consumes one empty row exactly. Iterate to bound; starting with max witness fills all integers. The real minimum equals the integer minimum by the analytic lower bound.
Glue cactus blocks sharing articulation v via conditional transportation in zero-v stratum size N0=N−a_v (disjoint N0=N). Given local zero counts x,y, attainable joint zero count interval [max(0,x+y−N0), min(x,y)] in real and integer models. Varying integer x,y in their local intervals causes no holes (adjacent intervals overlap/touch, both endpoints 1-Lipschitz). The global lower follows recursively since raw expressions combine by subtracting N0 and each clipped local bound ≤N0. Isolated vertex/edge are immediate. Upper is the previously proved general K4-minor-free case. No prefix claim.

## Independent exact replay
C3–C7: 63,969 finite tables and 32,569 fibres; added bowtie cactus 6,545 tables/4,489 fibres, triangle-bridge-square 8,385/5,697, theta K2,3 noncactus upper controls 6,545/5,157. Every fibre interval in cacti and integer upper in all graphs checked exactly.
Constructive descent: 227,940 tables with explicit empty row, widths n3..9, up to 3 additional rows for n≤6, otherwise 2; split steps 213,764; selected-cover descent steps 1,753 exactly; each checked margins and one-step zero reduction; private-edge zeros ≥2 per cover. Sharp witnesses n5..80, q2..floor((n−1)/2): 1,482 panels, 325,052 edge contingency checks, 81,263 singleton checks, 21,242 scale residue checks.
Replays follow.

### cycle_replay
```javascript

function graph(n,edges,cycles){return {n,edges,cycles};}
function cyc(n){return graph(n,Array.from({length:n},(_,i)=>[i,(i+1)%n]),[Array.from({length:n},(_,i)=>i)]);}
function marg(g,rows){let a=Array(g.n).fill(0),r=Array(g.edges.length).fill(0); for(let b of rows){for(let i=0;i<g.n;i++)a[i]+=(b>>i)&1;for(let j=0;j<r.length;j++){let [v,w]=g.edges[j];r[j]+=((b>>v)&1)*((b>>w)&1)}}return [a,r]}
function bounds(g,N,a,r,cactus=true){let [num,den]=[N,1];function cap(x,y=1){if(x*den<num*y){num=x;den=y}}let deg=Array(g.n).fill(0),d=[];g.edges.forEach(([v,w],e)=>{deg[v]++;deg[w]++;cap(N-a[v]-a[w]+r[e]);d.push(a[v]+a[w]-2*r[e])});deg.forEach((x,i)=>{if(!x)cap(N-a[i])});for(let c of g.cycles){let dd=c.map(e=>d[e]).sort((a,b)=>b-a),tot=dd.reduce((x,y)=>x+y,0),s=0;for(let i=0;i<dd.length;i++){s+=dd[i];if(i>=2&&i%2===0)cap(N*i-(2*s-tot),i)}} let lo=Math.max(0,N-a.reduce((x,y)=>x+y,0)+r.reduce((x,y)=>x+y,0)-g.cycles.reduce((x,c)=>x+Math.min(...c.map(e=>r[e])),0));return [Math.floor(num/den),lo,num,den]}
function enumerate(g,maxN,cactus=true){let tables=0,fibres=0;for(let N=0;N<=maxN;N++){let map=new Map();function go(rows,start){if(rows.length===N){tables++;let [a,r]=marg(g,rows),key=a.join(',')+'|'+r.join(','),z=rows.filter(x=>!x).length,old=map.get(key);if(old){old[0]|=1<<z}else map.set(key,[1<<z,a,r]);return;}for(let i=start;i<(1<<g.n);i++)go([...rows,i],i);}go([],0);fibres+=map.size;for(let [mask,a,r] of map.values()){let [hi,lo]=bounds(g,N,a,r,cactus);if((31-Math.clz32(mask))!==hi)throw Error('upper '+g.n);if(cactus){let expected=0;for(let z=lo;z<=hi;z++)expected|=1<<z;if(mask!==expected)throw Error('lower '+g.n);}}}return {tables,fibres}}
let out=[];for(let n=3;n<=7;n++)out.push({graph:'C'+n,...enumerate(cyc(n),n<7?3:2)});
out.push({graph:'bowtie',...enumerate(graph(5,[[0,1],[1,2],[2,0],[0,3],[3,4],[4,0]],[[0,1,2],[3,4,5]]),3)});
out.push({graph:'triangle-bridge-square',...enumerate(graph(7,[[0,1],[1,2],[2,0],[2,3],[3,4],[4,5],[5,6],[6,3]],[[0,1,2],[4,5,6,7]]),2)});
out.push({graph:'theta_K23',...enumerate(graph(5,[[0,2],[1,2],[0,3],[1,3],[0,4],[1,4]],[[0,1,2,3],[0,1,4,5],[2,3,4,5]]),3,false)});
return out;

```

### cycle_descent_replay
```javascript

function repeat(n){let full=(1<<n)-1;function bits(b,i){return (b>>((i+n)%n))&1}function runs(b){let out=[];for(let i=0;i<n;i++)if(bits(b,i)&&!bits(b,i-1)){let x=0,j=i;while(bits(b,j)){x|=1<<(j%n);j++}out.push({start:i,end:(j-1)%n,mask:x})}return out}
function marginal(rows){let a=Array(n).fill(0),r=Array(n).fill(0);for(let row of rows)for(let i=0;i<n;i++){a[i]+=bits(row,i);r[i]+=bits(row,i)*bits(row,i+1)}return [a,r]}
let tables=0,splits=0,covers=0,privateZeros=0;
function test(rows){tables++;let [a,r]=marginal(rows),L=Math.max(0,rows.length-a.reduce((x,y)=>x+y,0)+r.reduce((x,y)=>x+y,0)-Math.min(...r));while(rows.filter(x=>x===0).length>L){let old=rows.filter(x=>x===0).length,key=JSON.stringify(marginal(rows));let k=rows.findIndex(b=>b!==full&&runs(b).length>1);if(k>=0){let b=rows[k],s=runs(b)[0].mask;rows.splice(k,1,s);rows.splice(rows.indexOf(0),1,b^s);splits++}else{
let selections=[];for(let i=0;i<rows.length;i++){let b=rows[i];if(b&&b!==full){let run=runs(b)[0],es=[];for(let e=0;e<n;e++)if(bits(b,e)&&bits(b,e+1))es.push(e);selections.push({i,es,...run})}}
let cov=Array(n).fill(0);for(let s of selections)for(let e of s.es)cov[e]++;if(cov.some(x=>x===0))throw Error('not covered '+n+' '+rows);
for(let j=selections.length-1;j>=0;j--){let s=selections[j];if(s.es.every(e=>cov[e]>=2)){for(let e of s.es)cov[e]--;selections.splice(j,1)}}
if(selections.length<2)throw Error('minimal count');let zeros=cov.filter(x=>x===1).length;if(zeros<2)throw Error('private edges');privateZeros+=zeros;
let starts=Array(n).fill(0),ends=Array(n).fill(0);for(let s of selections){starts[s.start]++;ends[s.end]++}let flow=cov.map(x=>x-1),cut=flow.indexOf(0),active=[],out=[];
for(let j=1;j<=n;j++){let v=(cut+j)%n;for(let p=0;p<starts[v];p++)active.push(j);for(let p=0;p<ends[v];p++){if(!active.length)throw Error('bad end');let s=active.shift(),b=0;for(let w=s;w<=j;w++)b|=1<<((cut+w)%n);if(b===full)throw Error('full residual');out.push(b)}if(active.length!==flow[v])throw Error('bad flow')}
if(out.length!==selections.length)throw Error('path count');for(let s of selections.sort((a,b)=>b.i-a.i))rows.splice(s.i,1);rows.splice(rows.indexOf(0),1);rows.push(...out,full);covers++}
if(JSON.stringify(marginal(rows))!==key||rows.filter(x=>!x).length!==old-1)throw Error('marginal/step');}
}
for(let i=0;i<=full;i++)for(let j=i;j<=full;j++)test([0,i,j]);
if(n<=6)for(let i=0;i<=full;i++)for(let j=i;j<=full;j++)for(let k=j;k<=full;k++)test([0,i,j,k]);
return {n,tables,splits,covers,privateZeros}}
return Array.from({length:7},(_,i)=>repeat(i+3));

```

### cycle_sharp_replay
```javascript

let panels=0,edgeChecks=0,vertexChecks=0,gaps=0;
for(let n=5;n<=80;n++)for(let q=2;q<=Math.floor((n-1)/2);q++){
 let m=2*q+1,block=v=>Math.min(v,m-1), color=v=>v===m-1?2:v%2;
 let I=Array.from({length:3},(_,c)=>Array.from({length:n},(_,v)=>+(color(block(v))===c)));
 let R=Array.from({length:m},(_,s)=>Array.from({length:n},(_,v)=>+Array.from({length:q},(_,j)=>(2*j+s)%m).includes(block(v))));
 R.push(...Array.from({length:q-1},()=>Array(n).fill(0)));
 if(R.length!==3*q)throw Error('N');
 let d=[];for(let v=0;v<n;v++){
 if(R.reduce((a,b)=>a+b[v],0)!==q*I.reduce((a,b)=>a+b[v],0))throw Error('a');vertexChecks++;
 let w=(v+1)%n;
 for(let x=0;x<=1;x++)for(let y=0;y<=1;y++){if(R.reduce((a,b)=>a+ +(b[v]===x&&b[w]===y),0)!==q*I.reduce((a,b)=>a+ +(b[v]===x&&b[w]===y),0))throw Error('edge');edgeChecks++}
 d.push(I.reduce((a,b)=>a+(b[v]^b[w]),0));
 }
 let num=3,den=1; let cap=(x,y=1)=>{if(x*den<num*y){num=x;den=y}};
 for(let v=0;v<n;v++)cap(I.reduce((a,b)=>a+ +(b[v]===0&&b[(v+1)%n]===0),0));
 d.sort((a,b)=>b-a);let tot=d.reduce((a,b)=>a+b,0),s=0;
 for(let i=0;i<n;i++){s+=d[i];if(i>=2&&i%2===0)cap(3*i-2*s+tot,i)}
 if(num*q!==(q-1)*den)throw Error('U');
 for(let k=1;k<=q;k++){if((k*(q-1))%q!==(q-k)%q)throw Error('gap'); gaps++}
 panels++;
}
return {panels,edgeChecks,vertexChecks,gaps}

```
