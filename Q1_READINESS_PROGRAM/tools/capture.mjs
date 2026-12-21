// From repository root, pass a fresh output directory. Local assets only.
import { chromium } from 'playwright';
import { createServer } from 'vite';
import { mkdir, writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';
if(!process.argv[2]) throw new Error('Supply a new output directory');
const dir=resolve(process.argv[2]);
await mkdir(dir,{recursive:false});
const server=await createServer({logLevel:'silent',server:{host:'127.0.0.1',port:43817,strictPort:true,open:false}});
let browser;
try {
 await server.listen();
 browser=await chromium.launch({headless:true});
 const page=await browser.newPage({viewport:{width:1440,height:900},reducedMotion:'reduce',locale:'en-US',timezoneId:'UTC'});
 await page.route('**/*',r=>r.request().url().startsWith('http://127.0.0.1:43817/')?r.continue():r.abort());
 page.setDefaultTimeout(35000);
 const measurements=[];
 async function snap(id,scope){
  await page.evaluate(()=>document.fonts.ready);
  await page.waitForTimeout(900);
  const m=await scope.evaluate(root=>{
    const visible=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return s.visibility!=='hidden'&&s.display!=='none'&&r.width>0&&r.height>0&&r.right>0&&r.bottom>0&&r.left<innerWidth&&r.top<innerHeight};
    const btn=[...root.querySelectorAll('button')].filter(visible);
    const tiny=btn.filter(b=>{const r=b.getBoundingClientRect();return r.width<24||r.height<24});
    const fields=[...root.querySelectorAll('label,span,button,p,h1,h2,h3')].filter(e=>visible(e)&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()));
    const sizes={};for(const el of fields){let s=getComputedStyle(el).fontSize;sizes[s]=(sizes[s]||0)+1}
    return {width:innerWidth,height:innerHeight,buttons:btn.length,boxesUnder24:tiny.length,textNodeSizes:sizes,rootScrollWidth:root.scrollWidth,rootClientWidth:root.clientWidth};
  });
  await page.screenshot({path:resolve(dir,id+'.png'),animations:'disabled'});
  measurements.push({id,...m});console.log(id,m.buttons,m.boxesUnder24);
  await writeFile(resolve(dir,'observations.json'),JSON.stringify(measurements,null,2)+'\n');
 }
 await page.goto('http://127.0.0.1:43817/?e2e=1&view=ide',{waitUntil:'domcontentloaded'});
 const open=page.getByRole('button',{name:/^(Open Urban Analytics|Analytics)$/}).first();
 await open.waitFor();
 await snap('01-ide',page.locator('body'));
 await open.click();
 const modal=page.getByRole('dialog',{name:'Urban Analytics Workbench'});
 await modal.waitFor();
 const welcome=page.getByRole('button',{name:/Start Workbench/i}).first();
 if(await welcome.isVisible())await welcome.click();
 const tab=page.getByTestId('cp-tab-workflows');
 await tab.waitFor();
 await snap('02-urban',modal);
 await tab.click();
 const tile=page.getByTestId('flow-tile-site_suitability');
 await tile.waitFor();
 await snap('03-workflows',modal);
 await tile.click();
 await page.getByTestId('workflow-site_suitability-root').waitFor();
 await snap('04-suitability',modal);
 await page.setViewportSize({width:1280,height:600});
 await snap('05-short',modal);
 const close=modal.getByRole('button',{name:'Close detail panel'});
 if(await close.isVisible()){await close.click();await snap('05b-without-detail',modal);}
 await page.setViewportSize({width:1440,height:900});
 await modal.getByRole('button',{name:'Open Map Explorer (Ctrl+Shift+M)'}).click();
 const map=page.locator('[data-map-workspace-shell="modal"]').first();
 await map.waitFor();
 const start=page.getByTestId('map-start-dialog');
 if(await start.isVisible()){
   await snap('06-start',start);
   await start.getByRole('button',{name:/^Continue to map$/i}).click();
 }
 await map.getByTestId('activity-btn-layers').click();
 await snap('07-map',map);
 await page.setViewportSize({width:768,height:1024});
 await snap('08-tablet',map);
} finally {await browser?.close();await server.close()}
