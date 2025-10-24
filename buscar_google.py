from playwright.sync_api import sync_playwright
import time
import random

def main():
    with sync_playwright() as p:
        # Configurar el navegador para parecer más humano
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            viewport={'width': 1366, 'height': 768},
            user_agent='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36'
        )
        
        page = context.new_page()
        # Cambiar a YouTube
        page.goto("https://www.youtube.com")
        
        # Esperar un tiempo aleatorio
        time.sleep(random.uniform(1, 2))
        
        try:
            # Manejar diálogos de consentimiento si aparecen
            reject_button = page.get_by_role("button", name="Rechazar todo")
            if reject_button.is_visible():
                time.sleep(random.uniform(0.5, 1))
                reject_button.click()
        except:
            print("No se encontró el diálogo de cookies")

        print("Acceso a YouTube completado")
        time.sleep(3)
        browser.close()

if __name__ == "__main__":
    main()