import {chromium} from 'playwright';
import {mkdir} from 'node:fs/promises';
await mkdir('../docs/screenshots',{recursive:true});
const browser=await chromium.launch({headless:true});
try {
 const page=await browser.newPage({viewport:{width:1440,height:1000},deviceScaleFactor:1});
 await page.goto('http://127.0.0.1:5173');
 await page.getByRole('button',{name:'Read article'}).first().waitFor();
 await page.screenshot({path:'../docs/screenshots/home.png',fullPage:true});
 await page.getByRole('button',{name:'Dark mode'}).click();
 await page.screenshot({path:'../docs/screenshots/dark.png',fullPage:true});
 await page.getByRole('button',{name:'Light mode'}).click();
 await page.getByRole('button',{name:'Read article'}).first().click();
 await page.screenshot({path:'../docs/screenshots/article.png',fullPage:true});
 await page.getByRole('button',{name:'Write a story'}).click();
 await page.getByRole('textbox',{name:'Username'}).fill('demo');
 await page.getByLabel('Password',{exact:true}).fill('Journal-demo-2026!');
 await page.getByRole('button',{name:'Sign in',exact:true}).click();
 await page.getByRole('heading',{name:'Author workspace'}).waitFor();
 await page.screenshot({path:'../docs/screenshots/author.png',fullPage:true});
 const mobile=await browser.newPage({viewport:{width:390,height:844},isMobile:true,deviceScaleFactor:1,hasTouch:true});
 await mobile.goto('http://127.0.0.1:5173');
 await mobile.getByRole('button',{name:'Read article'}).first().waitFor();
 await mobile.screenshot({path:'../docs/screenshots/mobile.png',fullPage:true});
} finally {await browser.close();}
