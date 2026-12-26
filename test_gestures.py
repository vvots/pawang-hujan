from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',headless=True,args=['--no-sandbox'])
 c=b.new_context(viewport={'width':1440,'height':960});page=c.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('[data-lang=id]').click();page.locator('[data-a=new]').click()
 # stable legal swipe test: pick non-edge cloud with room to right.
 i=page.evaluate('game.board.findIndex((b,i)=>b.cloud>0&&i%6<5)')
 loc=page.locator(f'[data-cell="{i}"]');loc.scroll_into_view_if_needed();box=loc.bounding_box();x=box['x']+box['width']/2;y=box['y']+box['height']/2
 page.mouse.move(x,y);page.mouse.down();page.mouse.move(x+46,y);page.mouse.up();assert page.evaluate('game.breath')==1
 page.locator('[data-a=undo]').click();assert page.evaluate('game.breath')==2
 # Genuine double-tap variant on mouse uses consecutive pointer activations.
 i=page.evaluate('game.board.findIndex(b=>b.cloud===1||b.cloud===2)')
 loc=page.locator(f'[data-cell="{i}"]');loc.click();loc.click();assert page.evaluate('game.breath')==1
 page.locator('[data-a=undo]').click()
 # Long press sets split mode, then arrow performs split.
 i=page.evaluate('game.board.findIndex((b,i)=>b.cloud>=2&&i%6<5)');loc=page.locator(f'[data-cell="{i}"]');loc.scroll_into_view_if_needed();box=loc.bounding_box();page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2);page.mouse.down();page.wait_for_timeout(650);page.mouse.up();assert page.evaluate('mode')=='split'
 page.locator('[data-d="1"]').click();assert page.evaluate('game.breath')==0
 assert page.evaluate('!!ac && ac.state==="running"')
 # Real end-turn engine transitions in browser with no action strategy; loss modal (not an image mock).
 page.evaluate('''() => {game=newGame('LOSE0');let guard=0;while(!game.over&&guard++<100){if(game.phase==='charms')chooseCharm(game,game.offer[0]);else endTurn(game)}render();show('result')}''')
 assert page.evaluate('game.over&&!game.won');page.screenshot(path=str(root/'Pawang_Loss.png'),full_page=True);assert not errs,errs
 b.close();print('PASS swipe, double activation, long press + split direction, Web Audio running and real loss endpoint.')
