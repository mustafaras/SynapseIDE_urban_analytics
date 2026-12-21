// Node 24, repository root. In-memory fixtures only. No app state or network.
import { registerHooks } from 'node:module';
import { existsSync } from 'node:fs';
registerHooks({ resolve(spec, ctx, resolve) {
  if (spec.startsWith('.')) {
    for (const suffix of ['.ts', '/index.ts']) {
      const u = new URL(spec + suffix, ctx.parentURL);
      if (existsSync(u)) return {url:u.href,shortCircuit:true};
    }
  }
  return resolve(spec,ctx);
}});
const ctx = '../../src/features/urbanAnalytics/context/';
const ev = await import(ctx+'evidenceArtifacts.ts');
const {computeUrbanDataFitnessProfile: fitness} = await import(ctx+'dataFitness.ts');
const {validateUrbanMethodMetadata: check,URBAN_METHOD_VALIDITY_ENVELOPE_PRESETS: presets} = await import(ctx+'methodValidity.ts');
const {INDICATOR_CATALOG: catalog} = await import('../../src/features/urbanAnalytics/indicators/catalog.ts');
const {runSiteSuitabilityDemo: site,runAccessibilityDemo: access} = await import('../../src/centerpanel/Flows/workflowDemoRuntime.ts');
const {rookContiguity: rook, distanceBand: band} = await import('../../src/engine/spatial-stats/autocorrelation/SpatialWeights.ts');
const {moransI} = await import('../../src/engine/spatial-stats/autocorrelation/GlobalMoransI.ts');
const version = (i,title='Original') => ev.createUrbanEvidenceArtifact({id:String(i),title,kind:'workflow-run',sourceModule:'urban-analytics',linkedRunId:'r1'});
const first=version(0);
let list=[];
for(let i=0;i<=200;i++) list=ev.upsertUrbanEvidenceArtifact(list,version(i));
const replacement=ev.upsertUrbanEvidenceArtifact([first],version(0,'Replacement'));
const revision=ev.patchUrbanEvidenceArtifact(first,{linkedRunId:'r2'});
const base={id:'a',geometryType:'Polygon',crs:'EPSG:32636',license:'fixture',scale:'district',featureCount:50,missingValueCount:0,totalValueCount:50,fields:['n'],runtimeMode:'live',sourceKind:'imported'};
const assess=(layers)=>{
 const t=fitness({layers,analysisScale:'district',minimumFeatureCount:30,requiredFields:['n']});
 return {status:t.status,score:t.score,crs:t.crsFit,missing:t.missingInputs};
};
const {featureCount,missingValueCount,totalValueCount,...partial}=base;
const {runtimeMode,sourceKind,...unspecified}=base;
const suitability=(runs,layer='roads')=>site({criteria:[{name:'transit',weight:1,dataLayer:layer}],weightingMethod:'equal',constraints:[],monteCarloRuns:runs,outputTitle:'Fixture'});
const accessibility=poi=>access({mode:'walk',thresholdMinutes:20,selectedPOIs:[poi],populationWeighting:false,equityDimension:'none',outputTitle:'Fixture'});
const same=(a,b)=>JSON.stringify(a.areaSummaries)===JSON.stringify(b.areaSummaries);
const x=suitability(800);
const ring=(corners,i)=>({id:String(i),rings:[corners],centroid:[i,0]});
const a=[[0,0],[1,0],[1,1],[0,1],[0,0]];
const b=[[0,0],[-1,0],[-1,-1],[0,-1],[0,0]];
const split=[[1,0],[2,0],[2,1],[1,1],[1,.5],[1,0]];
const connected=other=>rook([a,other].map(ring)).weights.get(0).has(1);
const W=band([0,1,2,3].map(i=>({id:String(i),centroid:[i,0]})),1.1);
const moran=(values,permutations=99)=>{
 try {return moransI(values,W,{seed:42,permutations});}
 catch(e){return {rejected:e.message};}
};
const {CALCULATOR_REGISTRY:registry}=await import('../../src/features/urbanAnalytics/calculators/index.ts');
const {streamFlatGeobufByExtent}=await import('../../src/services/map/streaming/VectorStreamingService.ts');
const fgb=await import('flatgeobuf');
const adapter={exports:Object.keys(fgb),geojson:Object.keys(fgb.geojson??{}),fetchAttempted:false};
const savedFetch=globalThis.fetch;
globalThis.fetch=async()=>{adapter.fetchAttempted=true;throw Error('Offline probe stopped at transport');};
try {await streamFlatGeobufByExtent('https://example.invalid/fixture.fgb',{west:0,east:1,north:1,south:0}).next();}
catch(error){adapter.message=error.message;}
finally{globalThis.fetch=savedFetch;}
const methods=catalog.map(m=>({kind:m.kind,validity:check({...m,id:m.kind}).status,requiredCrs:m.validityEnvelope?.requiredCrs??null}));
const preset=presets['flow:accessibility'];
console.log(JSON.stringify({
 evidence:{after201:list.length,originalRetained:list.some(t=>t.id==='0'),sameIdTitle:replacement[0].title,patchedRun:[revision.id,revision.provenance.runId],originalRun:first.provenance.runId},
 fitness:{control:assess([base]),partialCounts:assess([base,{...partial,id:'b'}]),noModeOrSource:assess([unspecified]),unverifiedCode:assess([{...base,crs:'EPSG:99999999'}]),mixed:assess([{...base,runtimeMode:'demo'},{...base,id:'b',runtimeMode:'unknown'}])},
 workflows:{sameScoresWithDifferentPaths:same(x,suitability(800,'forests')),sameScoresBeyondCap:same(suitability(2400),suitability(9000)),report:x.reportText,runKeys:Object.keys(x.completedRun),sameScoresWithDifferentPois:same(accessibility('parks'),accessibility('clinics')),accessibilityReadiness:check({id:'accessibility',validityEnvelope:preset}).readinessStatus,requiredCrs:preset.requiredCrs??null},
 weights:{cornerOnly:connected(b),cornerRotated:connected([b[1],b[2],b[3],b[0],b[1]]),sharedSplitEdge:connected(split)},
 moran:{control:moran([1,2,3,4]),constant:moran([1,1,1,1]),nonFinite:moran([1,2,3,NaN]),fractional:moran([1,2,3,4],2.5)},
 adapter,registryCount:Object.keys(registry).length,registryOnly:Object.keys(registry).filter(k=>!catalog.some(m=>m.kind===k)),catalog:methods
},(_,v)=>typeof v==='number'&&!Number.isFinite(v)?String(v):v,2));
