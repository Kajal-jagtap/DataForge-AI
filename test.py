from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None,args=['--no-sandbox'])
    p = browser.new_page()
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.set_content(Path(__file__).with_name("index.html").read_text(encoding="utf-8"))
    p.set_default_timeout(3000)
    assert p.locator('#body tr').count() == 12, errors
    p.check('#drop')
    p.check('#unique')
    assert p.locator('#body tr').count() == 9
    assert p.evaluate("""parseCSV('a,b\\n"x,y","a""b"')[1]""")==['x,y','a"b']
    p.set_input_files('#file',dict(name='data.json',mimeType='application/json',buffer=b'[{"a":1},{"b":2}]'))
    p.wait_for_function('raw.length===2')
    assert p.evaluate('clean') == [['1',''],['','2']]
    with p.expect_download() as d:
        p.click('#csv')
    assert d.value.path().read_text().startswith('"a","b"')
    p.click('#play')
    p.evaluate('Math.random=()=>0.5')
    p.click('#start')
    p.keyboard.press('Space')
    assert p.evaluate('paused')
    p.keyboard.press('Space')
    p.wait_for_function('score>0')
    p.evaluate('time=29.99')
    p.click('#analyze')
    assert 'caught' in p.inner_text('#body')
    assert not errors, errors
    browser.close()
    print('Passed')
