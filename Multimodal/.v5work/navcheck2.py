from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge',headless=True)
 t=b.new_page();t.goto(Path('Lecture_Reference.html').resolve().as_uri());print(t.locator('article').count())
 for w in ('8','11','12','13','14','15'):
  t.select_option('#week',w)
  print(w,t.locator('article').count(),t.locator('aside a').count())
  if int(w)>11:
   t.select_option('#mode','v2');t.locator('article button').nth(1).click()
   t.wait_for_function('document.querySelector("audio").currentTime>1',timeout=4500)
   print(t.evaluate('document.querySelector("audio").currentTime'))
 t.select_option('#week','3');t.select_option('#status',label='의미 불명');print('flag',t.locator('article').count());b.close()

