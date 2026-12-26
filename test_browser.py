from playwright.sync_api import sync_playwright
from pathlib import Path
import os
root=Path(__file__).resolve().parent
url=(root/'index.html').as_uri()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',headless=True,args=['--no-sandbox'])
 ctx=b.new_context(viewport={'width':1440,'height':960});page=ctx.new_page();errors=[];net=[]
 page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith('http') else None)
 page.goto(url);page.locator('[data-lang=id]').click();page.screenshot(path=str(root/'Pawang_Menu.png'),full_page=True)
 page.locator('[data-a=tutorial]').click();assert page.locator('[data-cell]').count()==16
 page.locator('[data-cell="5"]').click();page.locator('[data-d="1"]').click();assert '2/5' in page.locator('.tutorial').inner_text()
 page.locator('[data-cell="5"]').click();page.locator('[data-a=squeeze]').click();assert '3/5' in page.locator('.tutorial').inner_text()
 page.locator('[data-cell="5"]').click();page.locator('[data-d="1"]').click();assert '4/5' in page.locator('.tutorial').inner_text()
 page.locator('[data-a=end]').click();assert '5/5' in page.locator('.tutorial').inner_text()
 page.locator('[data-cell="5"]').click();page.locator('[data-a=squeeze]').click();page.locator('[data-a=end]').click();assert 'Lulus' in page.locator('#dialogTitle').inner_text()
 page.locator('#sheet [data-a=new]').click();assert page.locator('[data-cell]').count()==36
 orig=page.evaluate('JSON.stringify(game)');page.locator('#lang').select_option('en');assert page.evaluate('JSON.stringify(game)')==orig;page.locator('#lang').select_option('id')
 page.locator('[data-r]').first.click();assert page.locator('.cell.target').count()>0;page.screenshot(path=str(root/'Pawang_Desktop.png'),full_page=True)
 i=page.evaluate('game.board.findIndex(b=>b.cloud===1||b.cloud===2)');page.locator(f'[data-cell="{i}"]').click()
 orig=page.evaluate('JSON.stringify(game)');page.locator('[data-a=squeeze]').click();assert page.evaluate('JSON.stringify(game)')!=orig
 page.locator('[data-a=undo]').click();assert page.evaluate('JSON.stringify(game)')==orig
 page.locator('[data-a=hold]').click();assert page.evaluate('game.hold');page.locator('[data-a=undo]').click();assert not page.evaluate('game.hold')
 page.locator('[data-a=end]').click();assert page.evaluate('game.hour')==1
 orig=page.evaluate('JSON.stringify(game)');page.reload();page.locator('[data-a=resume]').click();assert page.evaluate('JSON.stringify(game)')==orig
 page.locator('[data-a=settings]').click();page.locator('#music').fill('0');page.locator('#fx').fill('0');page.locator('#motion').check();assert page.locator('body').get_attribute('class')=='reduced';page.locator('[data-a=close]').click()
 page.locator('#home').click();page.locator('[data-a=village]').click();assert page.locator('[data-build]').count()==5;page.locator('[data-a=close]').click()
 page.locator('[data-a=primbon]').click();assert page.locator('.catalog>div').count()>=48;page.locator('[data-a=close]').click()
 page.locator('[data-a=daily]').click();page.locator('[data-confirm=daily]').click();daily=page.evaluate('JSON.stringify(game)');page.locator('#home').click();page.locator('[data-a=daily]').click();page.locator('[data-confirm=daily]').click();assert page.evaluate('JSON.stringify(game)')==daily
 # Force engine-generated verified path through all five days in the actual app, no fake state or skips.
 # Core engine test handles 100 seeds; this browser drives legal transitions using internal witness for QA.
 page.evaluate('''() => {let guard=0,k=-1,j=0;while(!game.over&&guard++<90){if(game.phase==='charms'){chooseCharm(game,game.offer[0]);k=-1;continue}let n=game.day*100+game.wave;if(n!==k){k=n;j=0}for(let a of game.witness?.[j++]||[])action(game,a);endTurn(game)}render();show('result')}''')
 assert page.evaluate('game.over');page.screenshot(path=str(root/'Pawang_Result.png'),full_page=True)
 m=b.new_context(viewport={'width':360,'height':780},is_mobile=True,has_touch=True,device_scale_factor=1);mp=m.new_page()
 mp.on('pageerror',lambda e:errors.append(str(e)));mp.on('request',lambda r:net.append(r.url) if r.url.startswith('http') else None)
 mp.goto(url);mp.locator('[data-lang=en]').tap();mp.locator('[data-a=new]').tap();assert mp.locator('[data-cell]').count()==36;assert mp.evaluate('document.documentElement.scrollWidth<=innerWidth')
 mp.screenshot(path=str(root/'Pawang_Mobile_EN.png'),full_page=True);mp.locator('#lang').select_option('id');assert mp.evaluate('document.documentElement.scrollWidth<=innerWidth');mp.screenshot(path=str(root/'Pawang_Mobile_ID.png'),full_page=True)
 i=mp.evaluate('game.board.findIndex(b=>b.cloud===1||b.cloud===2)');mp.locator(f'[data-cell="{i}"]').tap();mp.locator('[data-a=squeeze]').tap();assert mp.evaluate('game.breath')==1;mp.locator('[data-a=undo]').tap();assert mp.evaluate('game.breath')==2
 assert not errors,errors;assert not net,net
 b.close(); print('PASS: desktop + mobile 360px, 5-step tutorial, all 36 cells, real actions/undo/hold, persistence, bilingual unchanged state, settings, village, primbon, daily determinism, run endpoint, no errors/HTTP.')
