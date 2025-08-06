import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        
        context = await browser.new_context(
            viewport={"width": 1000, "height": 500}
            )
        
        page = await context.new_page()

        await page.goto("https://web.whatsapp.com")

        print("Escanea el código QR (tienes 30 segundos)...")
        await page.wait_for_timeout(30000) 

        await page.locator('span[title="Mami"]').click()

        await page.wait_for_selector('div[contenteditable="true"]')

        await page.locator('div[contenteditable="true"]').last.fill("Hola, este es un mensaje automático de prueba.")

        await page.locator('div[contenteditable="true"]').last.press("Enter")

        print("Mensaje enviado a Mami.")
        await page.wait_for_timeout(5000)
    

asyncio.run(main())