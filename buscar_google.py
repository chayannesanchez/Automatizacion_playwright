# ...existing code...
from playwright.sync_api import sync_playwright
import time
import random

def try_click(page, selectors, timeout=2500):
    for sel in selectors:
        try:
            page.wait_for_selector(sel, timeout=timeout)
            page.click(sel)
            time.sleep(random.uniform(0.3, 0.8))
            return True
        except:
            pass
    return False

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            viewport={'width': 1366, 'height': 768},
            user_agent='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
            locale='es-ES'
        )
        page = context.new_page()
        page.goto("https://www.youtube.com", wait_until="networkidle")
        time.sleep(random.uniform(1, 2))

        # Intentar cerrar banners / consentimientos / modals comunes
        overlay_selectors = [
            'tp-yt-paper-dialog tp-yt-paper-button:has-text("No, gracias")',
            'tp-yt-paper-dialog tp-yt-paper-button:has-text("Rechazar todo")',
            'button:has-text("No, gracias")',
            'button:has-text("Rechazar todo")',
            'button:has-text("Aceptar todo")',
            'ytd-consent-bump-v2-lightbox tp-yt-paper-button',
            'yt-masthead button[aria-label="Cerrar"]',
            'tp-yt-paper-button[aria-label="Reject all"]',
        ]
        try_click(page, overlay_selectors, timeout=2000)

        # Intentar varios selectores del campo de búsqueda
        search_selectors = [
            'input#search',
            'input[aria-label="Buscar"]',
            'input[placeholder="Buscar"]',
            'input[aria-label="Search"]'
        ]

        search_input = None
        for sel in search_selectors:
            try:
                page.wait_for_selector(sel, timeout=4000)
                search_input = page.locator(sel)
                if search_input.is_visible():
                    break
            except:
                search_input = None

        if not search_input:
            # Tomar captura para depuración y salir
            page.screenshot(path="youtube_no_search.png")
            print("No se encontró el campo de búsqueda. Captura: youtube_no_search.png")
            browser.close()
            return

        # Escribir la consulta y buscar
        query = "tiros de mi canana vicente fernández"
        for ch in query:
            try:
                search_input.type(ch, delay=random.uniform(60, 140))
            except:
                pass
        time.sleep(random.uniform(0.4, 0.8))
        search_input.press("Enter")

        # Abrir primer video disponible
        try:
            page.wait_for_selector('ytd-video-renderer, ytd-grid-video-renderer, ytd-rich-item-renderer', timeout=10000)
            first_video = page.locator('ytd-video-renderer, ytd-grid-video-renderer, ytd-rich-item-renderer').first
            first_video.scroll_into_view_if_needed()
            time.sleep(random.uniform(0.4, 0.9))
            first_video.click()
            page.wait_for_selector('video', timeout=10000)
            print("Reproduciendo resultado para:", query)
            time.sleep(12)
        except Exception as e:
            print("No se pudo reproducir el video:", e)

        browser.close()

if __name__ == "__main__":
    main()
# ...existing code...