// Offline library smoke test. Clipboard writes stay inside this disposable page.
import {chromium} from 'playwright';
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const root=new URL('../',import.meta.url);
const read=path=>readFileSync(new URL(path,root),'utf8').replaceAll('\r\n','\n');
const browser=await chromium.launch({headless:true});
try{
 const page=await browser.newPage({viewport:{width:1440,height:920}});
 const errors=[];
 page.on('pageerror',err=>errors.push(err.message));
 await page.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>{window.pasted=text}}}));
 await page.goto(new URL('index.html',root).href);
 const count=()=>page.locator('.item').count();
 const total=await count();
 assert.equal(total,731);
 const answers=await page.evaluate(async()=>{
   const results=[];
   const list=el('list');
   // Check every prompt using the normal render and copy handlers without reflowing 731 rows each time.
   list.replaceChildren();
   for(const t of data){choose(t.id);el('copy').click();await Promise.resolve();results.push([t.id,window.pasted,el('md').getAttribute('href')]);}
   refresh();
   return results;
 });
 const book=read('ALL_PROMPTS.md').split('```text\n').slice(1).map(x=>x.split('\n```')[0]);
 assert.equal(book.length,total);
 for(const [i,[id,text,path]] of answers.entries()){
   assert.equal(path,'prompts/'+String(i+1).padStart(3,'0')+'_'+id+'.md');
   assert.equal(text,read(path).split('```text\n')[1].split('\n```')[0]);
   assert.equal(text,book[i]);
 }
 console.log('Clipboard double, Markdown and book agree on',answers.length);
 await page.fill('#query','007');
 assert.equal(await count(),1);
 assert.equal(await page.getAttribute('#md','href'),'prompts/007_D03.md');
 await page.fill('#query','');
 await page.selectOption('#kind','Design');
 assert.equal(await count(),76);
 await page.fill('#query','D03');
 assert.equal(await count(),1);
 assert.match(await page.locator('#test').innerText(),/640/);
 assert.match(await page.locator('#shot').getAttribute('href'),/02-urban/);
 await page.locator('summary').click();
 assert.ok(await page.locator('#notes p').count()>0);
 await page.locator('#deps a').first().click();
 assert.equal(await count(),total);
 assert.match(await page.inputValue('#prompt'),/D02/);
 await page.fill('#query','G09');
 assert.ok(await count()>2);
 await page.fill('#query','nothinglikeit8699');
 assert.equal(await count(),0);
 await page.click('button[type=reset]');
 await page.waitForFunction(()=>visible.length===data.length);
 const fit=async()=>{
   for(const width of [1440,1024,768,390,320]){
     await page.setViewportSize({width,height:800});
     assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow at '+width);
   }
 };
 await fit();
 await page.goto(new URL('design/index.html',root).href);
 await page.evaluate(async()=>{await Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode()}))});
 assert.equal(await page.locator('img').count(),9);
 assert.equal(await page.locator('li a').count(),76);
 await fit();
 await page.locator('li a[href$="#D26"]').click();
 await page.waitForFunction(()=>document.getElementById('prompt')?.value.includes('/ D26 /'));
 assert.deepEqual(errors,[]);
 console.log('Filters, dependencies, atlas links, 9 PNGs and widths 320–1440 passed');
}finally{await browser.close()}
